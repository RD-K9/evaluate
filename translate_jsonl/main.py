"""
CLI: đọc JSONL (messages user/assistant), detect vi↔lo bằng Google REST v3,
dịch Google + Gemini (OpenRouter), ghi Excel 3 cột: gg dịch, gemini, nhãn.
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import httpx
from dotenv import load_dotenv
from google.auth.transport.requests import Request
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from tqdm import tqdm

import google.auth

load_dotenv()

GOOGLE_BASE = "https://translate.googleapis.com/v3"
OPENROUTER_DEFAULT_BASE = "https://openrouter.ai/api/v1"
SCOPES = ("https://www.googleapis.com/auth/cloud-translation",)

_google_creds = None

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger(__name__)


def _env_bool(name: str, default: bool = False) -> bool:
    v = os.getenv(name)
    if v is None:
        return default
    return v.strip().lower() in ("1", "true", "yes", "on")


def _env_float(name: str, default: float) -> float:
    v = os.getenv(name)
    if v is None or v.strip() == "":
        return default
    return float(v)


@dataclass
class GoogleConfig:
    project_id: str
    parent: str


def load_google_config() -> GoogleConfig:
    pid = os.getenv("GOOGLE_CLOUD_PROJECT", "").strip()
    if not pid:
        log.error("Thiếu GOOGLE_CLOUD_PROJECT trong .env")
        sys.exit(1)
    return GoogleConfig(project_id=pid, parent=f"projects/{pid}")


def google_headers() -> dict[str, str]:
    global _google_creds
    if _google_creds is None:
        _google_creds, _ = google.auth.default(scopes=SCOPES)
    if not _google_creds.valid:
        _google_creds.refresh(Request())
    return {
        "Authorization": f"Bearer {_google_creds.token}",
        "Content-Type": "application/json",
    }


def extract_user_text(obj: dict[str, Any]) -> str | None:
    for msg in obj.get("messages", []):
        if msg.get("role") != "user":
            continue
        content = msg.get("content")
        if isinstance(content, str):
            t = content.strip()
            return t if t else None
        if isinstance(content, list):
            for block in content:
                if not isinstance(block, dict):
                    continue
                if "text" in block and block["text"] is not None:
                    t = str(block["text"]).strip()
                    if t:
                        return t
        return None
    return None


def extract_assistant_text(obj: dict[str, Any]) -> str | None:
    for msg in obj.get("messages", []):
        if msg.get("role") != "assistant":
            continue
        content = msg.get("content")
        if isinstance(content, str):
            t = content.strip()
            return t if t else None
        if isinstance(content, list):
            parts: list[str] = []
            for block in content:
                if isinstance(block, dict) and block.get("text") is not None:
                    parts.append(str(block["text"]))
            if parts:
                return "\n".join(parts).strip()
        return None
    return None


def api_detect_language(
    client: httpx.Client,
    cfg: GoogleConfig,
    text: str,
) -> tuple[str | None, float]:
    url = f"{GOOGLE_BASE}/{cfg.parent}:detectLanguage"
    body = {"content": text, "mimeType": "text/plain"}
    r = client.post(url, headers=google_headers(), json=body, timeout=120.0)
    r.raise_for_status()
    data = r.json()
    langs = data.get("languages") or []
    if not langs:
        return None, 0.0
    top = max(langs, key=lambda x: float(x.get("confidence") or 0.0))
    code = (top.get("languageCode") or "").strip()
    conf = float(top.get("confidence") or 0.0)
    return (code if code else None), conf


def api_romanize(client: httpx.Client, cfg: GoogleConfig, text: str, source_lang: str) -> str:
    url = f"{GOOGLE_BASE}/{cfg.parent}:romanizeText"
    body = {"contents": [text], "sourceLanguageCode": source_lang}
    r = client.post(url, headers=google_headers(), json=body, timeout=120.0)
    r.raise_for_status()
    data = r.json()
    roms = data.get("romanizations") or []
    if not roms:
        return text
    rt = roms[0].get("romanizedText")
    return rt if isinstance(rt, str) and rt.strip() else text


def api_translate(
    client: httpx.Client,
    cfg: GoogleConfig,
    text: str,
    source_lang: str,
    target_lang: str,
) -> str:
    url = f"{GOOGLE_BASE}/{cfg.parent}:translateText"
    body = {
        "contents": [text],
        "sourceLanguageCode": source_lang,
        "targetLanguageCode": target_lang,
        "mimeType": "text/plain",
    }
    r = client.post(url, headers=google_headers(), json=body, timeout=120.0)
    r.raise_for_status()
    data = r.json()
    translations = data.get("translations") or []
    if not translations:
        return ""
    t = translations[0].get("translatedText")
    return t if isinstance(t, str) else ""


def pipeline_input_text(
    client: httpx.Client,
    cfg: GoogleConfig,
    original: str,
    detected: str,
    use_romanize: bool,
) -> str:
    """Chuỗi đưa vào translateText và Gemini (sau detect)."""
    if not use_romanize:
        return original
    if detected == "lo":
        return api_romanize(client, cfg, original, "lo")
    return original


def target_for_source(src: str) -> str | None:
    if src == "vi":
        return "lo"
    if src == "lo":
        return "vi"
    return None


def openrouter_translate(
    client: httpx.Client,
    api_key: str,
    base_url: str,
    model: str,
    text: str,
    source_lang: str,
    target_lang: str,
) -> str:
    if source_lang == "vi":
        prefix = "vi→lo:"
    elif source_lang == "lo":
        prefix = "lo→vi:"
    else:
        prefix = f"{source_lang}→{target_lang}:"
    user_content = f"{prefix}\n{text}\n(Chỉ bản dịch, không giải thích.)"
    n = max(len(text), 32)
    max_tokens = min(512, max(128, n * 3))
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": user_content}],
        "temperature": 0,
        "max_tokens": max_tokens,
    }
    url = f"{base_url.rstrip('/')}/chat/completions"
    r = client.post(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/local/translate-jsonl",
            "X-Title": "translate-jsonl",
        },
        json=payload,
        timeout=120.0,
    )
    r.raise_for_status()
    data = r.json()
    choices = data.get("choices") or []
    if not choices:
        return ""
    msg = choices[0].get("message") or {}
    content = msg.get("content")
    if isinstance(content, str):
        return clean_llm_output(content)
    if isinstance(content, list):
        parts = []
        for p in content:
            if isinstance(p, dict) and p.get("type") == "text":
                parts.append(p.get("text") or "")
        return clean_llm_output("".join(parts))
    return ""


_LLM_NOISE = re.compile(
    r"^(here\'?s\s+(the\s+)?(translation|translated)|translation:|the\s+translation\s+is)[:\s]*",
    re.IGNORECASE | re.MULTILINE,
)


def clean_llm_output(s: str) -> str:
    s = s.strip()
    s = _LLM_NOISE.sub("", s).strip()
    s = s.strip('"\'')
    return s


def write_excel(
    path: Path,
    rows: list[tuple[str, str, str]],
    include_source: bool,
    sources: list[str] | None = None,
) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "translations"
    if include_source and sources is not None:
        ws.append(["nguồn", "gg dịch", "gemini", "nhãn"])
        for i, row in enumerate(rows):
            ws.append([sources[i], row[0], row[1], row[2]])
    else:
        ws.append(["gg dịch", "gemini", "nhãn"])
        for row in rows:
            ws.append(list(row))
    for col in range(1, ws.max_column + 1):
        ws.column_dimensions[get_column_letter(col)].width = 48
    wb.save(path)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="JSONL → Excel (Google + OpenRouter Gemini).")
    p.add_argument("input_jsonl", type=Path, help="File JSONL đầu vào")
    p.add_argument("-o", "--output", type=Path, default=Path("output.xlsx"), help="File .xlsx đầu ra")
    p.add_argument("--delay", type=float, default=0.5, help="Giây nghỉ giữa các dòng (API)")
    p.add_argument("--limit", type=int, default=0, help="Chỉ xử lý N dòng đầu (0 = hết)")
    p.add_argument("--model", type=str, default="", help="Override OPENROUTER_MODEL")
    p.add_argument(
        "--include-source",
        action="store_true",
        help="Thêm cột nguồn (câu gốc)",
    )
    return p.parse_args()


def main() -> None:
    args = parse_args()
    use_romanize = _env_bool("USE_ROMANIZE", False)
    min_conf = _env_float("MIN_DETECT_CONFIDENCE", 0.0)

    or_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not or_key:
        log.error("Thiếu OPENROUTER_API_KEY trong .env")
        sys.exit(1)
    model = (args.model or os.getenv("OPENROUTER_MODEL") or "google/gemini-2.0-flash-001").strip()
    or_base = os.getenv("OPENROUTER_BASE_URL", OPENROUTER_DEFAULT_BASE).strip()

    cfg = load_google_config()
    input_path = args.input_jsonl
    if not input_path.is_file():
        log.error("Không tìm thấy file: %s", input_path)
        sys.exit(1)

    lines_raw = input_path.read_text(encoding="utf-8").splitlines()
    if args.limit and args.limit > 0:
        lines_raw = lines_raw[: args.limit]

    rows: list[tuple[str, str, str]] = []
    sources: list[str] = []

    with httpx.Client() as http:
        for line_no, line in enumerate(tqdm(lines_raw, desc="Dòng"), start=1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as e:
                log.warning("Dòng %s: JSON lỗi — %s", line_no, e)
                rows.append(("", "", ""))
                if args.include_source:
                    sources.append("")
                continue

            text = extract_user_text(obj)
            label = extract_assistant_text(obj) or ""

            if not text:
                log.warning("Dòng %s: thiếu user text", line_no)
                rows.append(("", "", label))
                if args.include_source:
                    sources.append("")
                continue

            try:
                detected, conf = api_detect_language(http, cfg, text)
            except Exception as e:
                log.warning("Dòng %s: detectLanguage lỗi — %s", line_no, e)
                rows.append(("", "", label))
                if args.include_source:
                    sources.append(text)
                time.sleep(args.delay)
                continue

            if detected not in ("vi", "lo") or conf < min_conf:
                log.warning(
                    "Dòng %s: bỏ qua dịch (detect=%s, conf=%.3f)",
                    line_no,
                    detected,
                    conf,
                )
                rows.append(("", "", label))
                if args.include_source:
                    sources.append(text)
                time.sleep(args.delay)
                continue

            tgt = target_for_source(detected)
            assert tgt is not None
            work_text = pipeline_input_text(http, cfg, text, detected, use_romanize)

            gg = ""
            try:
                gg = api_translate(http, cfg, work_text, detected, tgt)
            except Exception as e:
                log.warning("Dòng %s: Google translateText lỗi — %s", line_no, e)

            gem = ""
            try:
                gem = openrouter_translate(
                    http, or_key, or_base, model, work_text, detected, tgt
                )
            except Exception as e:
                log.warning("Dòng %s: OpenRouter lỗi — %s", line_no, e)

            rows.append((gg, gem, label))
            if args.include_source:
                sources.append(text)

            time.sleep(args.delay)

    out = args.output
    out.parent.mkdir(parents=True, exist_ok=True)
    write_excel(
        out,
        rows,
        include_source=args.include_source,
        sources=sources if args.include_source else None,
    )
    log.info("Đã ghi %s (%s dòng)", out, len(rows))


if __name__ == "__main__":
    main()
