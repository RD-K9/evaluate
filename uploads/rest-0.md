Source URL: https://docs.cloud.google.com/translate/docs/reference/rest
Title: Cloud Translation API  |  Google Cloud Documentation

 Skip to main content 

Google Cloud Documentation 

 Technology areas 

close 

* AI and ML
* Application development
* Application hosting
* Compute
* Data analytics and pipelines
* Databases
* Distributed, hybrid, and multicloud
* Industry solutions
* Migration
* Networking
* Observability and monitoring
* Security
* Storage

 Cross-product tools 

close 

* Access and resources management
* Costs and usage management
* Infrastructure as code
* SDK, languages, frameworks, and tools

/ 

 Console 
* English
* Deutsch
* Español – América Latina
* Français
* Português – Brasil
* 中文 – 简体
* 日本語
* 한국어
Sign in 

* Cloud Translation

Start free 

 Overview  Guides  API and references  Samples  Resources 

Google Cloud Documentation 

* Technology areas  
   * More  
   * Overview  
   * Guides  
   * API and references  
   * Samples  
   * Resources
* Cross-product tools  
   * More
* Console

* Translation API
* API usage overview
* Authenticate to Cloud Translation
* Client libraries  
   * Basic edition  
         * Overview  
         * C#  
         * Go  
         * Java  
         * Node.js  
         * PHP  
         * Python  
         * Ruby  
   * Advanced edition  
         * Overview  
         * C++  
         * C#  
         * Go  
         * Java  
         * Node.js  
         * PHP  
         * Python  
         * Ruby
* REST reference  
   * Basic  
         * translate  
         * detect  
         * languages  
   * Advanced  
         * Overview  
         * v3  
                  * REST Resources  
                  * projects  
                              * Overview  
                              * detectLanguage  
                              * getSupportedLanguages  
                              * romanizeText  
                              * translateText  
                  * projects.locations  
                              * Overview  
                              * adaptiveMtTranslate  
                              * batchTranslateDocument  
                              * batchTranslateText  
                              * detectLanguage  
                              * get  
                              * getSupportedLanguages  
                              * list  
                              * romanizeText  
                              * translateDocument  
                              * translateText  
                  * projects.locations.adaptiveMtDatasets  
                              * Overview  
                              * create  
                              * delete  
                              * get  
                              * importAdaptiveMtFile  
                              * list  
                  * projects.locations.adaptiveMtDatasets.adaptiveMtFiles  
                              * Overview  
                              * delete  
                              * get  
                              * list  
                  * projects.locations.adaptiveMtDatasets.adaptiveMtFiles.adaptiveMtSentences  
                              * Overview  
                              * list  
                  * projects.locations.adaptiveMtDatasets.adaptiveMtSentences  
                              * Overview  
                              * list  
                  * projects.locations.datasets  
                              * Overview  
                              * create  
                              * delete  
                              * exportData  
                              * get  
                              * importData  
                              * list  
                  * projects.locations.datasets.examples  
                              * Overview  
                              * list  
                  * projects.locations.glossaries  
                              * Overview  
                              * create  
                              * delete  
                              * get  
                              * list  
                              * patch  
                  * projects.locations.glossaries.glossaryEntries  
                              * Overview  
                              * create  
                              * delete  
                              * get  
                              * list  
                              * patch  
                  * projects.locations.models  
                              * Overview  
                              * create  
                              * delete  
                              * get  
                              * list  
                  * projects.locations.operations  
                              * Overview  
                              * cancel  
                              * delete  
                              * get  
                              * list  
                              * wait  
                  * Types  
                  * DetectLanguageResponse  
                  * GcsDestination  
                  * GcsInputSource  
                  * ListAdaptiveMtSentencesResponse  
                  * ListLocationsResponse  
                  * ListOperationsResponse  
                  * RomanizeTextResponse  
                  * SupportedLanguages  
                  * TranslateTextGlossaryConfig  
                  * TranslateTextResponse  
                  * TransliterationConfig  
         * v3beta1  
                  * REST Resources  
                  * projects  
                              * Overview  
                              * detectLanguage  
                              * getSupportedLanguages  
                              * translateText  
                  * projects.locations  
                              * Overview  
                              * batchTranslateDocument  
                              * batchTranslateText  
                              * detectLanguage  
                              * get  
                              * getSupportedLanguages  
                              * list  
                              * translateDocument  
                              * translateText  
                  * projects.locations.glossaries  
                              * Overview  
                              * create  
                              * delete  
                              * get  
                              * list  
                  * projects.locations.operations  
                              * Overview  
                              * cancel  
                              * delete  
                              * get  
                              * list  
                              * wait  
                  * Types  
                  * DetectLanguageResponse  
                  * GcsDestination  
                  * ListLocationsResponse  
                  * ListOperationsResponse  
                  * SupportedLanguages  
                  * TranslateTextGlossaryConfig  
                  * TranslateTextResponse
* RPC reference  
   * Overview  
   * google.cloud.location  
   * google.cloud.translate.v2  
   * google.cloud.translation.v3  
   * google.cloud.translation.v3beta1  
   * google.iam.v1  
   * google.longrunning  
   * google.rpc
* AI and ML
* Application development
* Application hosting
* Compute
* Data analytics and pipelines
* Databases
* Distributed, hybrid, and multicloud
* Industry solutions
* Migration
* Networking
* Observability and monitoring
* Security
* Storage
* Access and resources management
* Costs and usage management
* Infrastructure as code
* SDK, languages, frameworks, and tools

* Home
* Documentation
* AI and ML
* Cloud Translation
* API and references

 Send feedback 

#  Cloud Translation API  Stay organized with collections  Save and categorize content based on your preferences. 

Integrates text translation into your website or application.

* REST Resource: v3beta1.projects
* REST Resource: v3beta1.projects.locations
* REST Resource: v3beta1.projects.locations.glossaries
* REST Resource: v3beta1.projects.locations.operations
* REST Resource: v3.projects
* REST Resource: v3.projects.locations
* REST Resource: v3.projects.locations.adaptiveMtDatasets
* REST Resource: v3.projects.locations.adaptiveMtDatasets.adaptiveMtFiles
* REST Resource: v3.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.adaptiveMtSentences
* REST Resource: v3.projects.locations.adaptiveMtDatasets.adaptiveMtSentences
* REST Resource: v3.projects.locations.datasets
* REST Resource: v3.projects.locations.datasets.examples
* REST Resource: v3.projects.locations.glossaries
* REST Resource: v3.projects.locations.glossaries.glossaryEntries
* REST Resource: v3.projects.locations.models
* REST Resource: v3.projects.locations.operations

## Service: translate.googleapis.com

To call this service, we recommend that you use the Google-provided client libraries. If your application needs to use your own libraries to call this service, use the following information when you make the API requests.

### Discovery document

A Discovery Document is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery documents:

* <https://translate.googleapis.com/$discovery/rest?version=v3>
* <https://translate.googleapis.com/$discovery/rest?version=v3beta1>

### Service endpoint

A service endpoint is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

* `https://translate.googleapis.com`

## REST Resource: v3beta1.projects

| Methods                                                                                        |                                                                                                              |
| ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| [detectLanguage](/translate/docs/reference/rest/v3beta1/projects/detectLanguage)               | POST /v3beta1/{parent=projects/\*}:detectLanguage  Detects the language of text within a request.            |
| [getSupportedLanguages](/translate/docs/reference/rest/v3beta1/projects/getSupportedLanguages) | GET /v3beta1/{parent=projects/\*}/supportedLanguages  Returns a list of supported languages for translation. |
| [translateText](/translate/docs/reference/rest/v3beta1/projects/translateText)                 | POST /v3beta1/{parent=projects/\*}:translateText  Translates input text and returns translated text.         |

## REST Resource: v3beta1.projects.locations

| Methods                                                                                                    |                                                                                                                                           |
| ---------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| [batchTranslateDocument](/translate/docs/reference/rest/v3beta1/projects.locations/batchTranslateDocument) | POST /v3beta1/{parent=projects/\*/locations/\*}:batchTranslateDocument  Translates a large volume of document in asynchronous batch mode. |
| [batchTranslateText](/translate/docs/reference/rest/v3beta1/projects.locations/batchTranslateText)         | POST /v3beta1/{parent=projects/\*/locations/\*}:batchTranslateText  Translates a large volume of text in asynchronous batch mode.         |
| [detectLanguage](/translate/docs/reference/rest/v3beta1/projects.locations/detectLanguage)                 | POST /v3beta1/{parent=projects/\*/locations/\*}:detectLanguage  Detects the language of text within a request.                            |
| [get](/translate/docs/reference/rest/v3beta1/projects.locations/get)                                       | GET /v3beta1/{name=projects/\*/locations/\*}  Gets information about a location.                                                          |
| [getSupportedLanguages](/translate/docs/reference/rest/v3beta1/projects.locations/getSupportedLanguages)   | GET /v3beta1/{parent=projects/\*/locations/\*}/supportedLanguages  Returns a list of supported languages for translation.                 |
| [list](/translate/docs/reference/rest/v3beta1/projects.locations/list)                                     | GET /v3beta1/{name=projects/\*}/locations  Lists information about the supported locations for this service.                              |
| [translateDocument](/translate/docs/reference/rest/v3beta1/projects.locations/translateDocument)           | POST /v3beta1/{parent=projects/\*/locations/\*}:translateDocument  Translates documents in synchronous mode.                              |
| [translateText](/translate/docs/reference/rest/v3beta1/projects.locations/translateText)                   | POST /v3beta1/{parent=projects/\*/locations/\*}:translateText  Translates input text and returns translated text.                         |

## REST Resource: v3beta1.projects.locations.glossaries

| Methods                                                                               |                                                                                                                                                        |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [create](/translate/docs/reference/rest/v3beta1/projects.locations.glossaries/create) | POST /v3beta1/{parent=projects/\*/locations/\*}/glossaries  Creates a glossary and returns the long-running operation.                                 |
| [delete](/translate/docs/reference/rest/v3beta1/projects.locations.glossaries/delete) | DELETE /v3beta1/{name=projects/\*/locations/\*/glossaries/\*}  Deletes a glossary, or cancels glossary construction if the glossary isn't created yet. |
| [get](/translate/docs/reference/rest/v3beta1/projects.locations.glossaries/get)       | GET /v3beta1/{name=projects/\*/locations/\*/glossaries/\*}  Gets a glossary.                                                                           |
| [list](/translate/docs/reference/rest/v3beta1/projects.locations.glossaries/list)     | GET /v3beta1/{parent=projects/\*/locations/\*}/glossaries  Lists glossaries in a project.                                                              |

## REST Resource: v3beta1.projects.locations.operations

| Methods                                                                               |                                                                                                                                                                                                |
| ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [cancel](/translate/docs/reference/rest/v3beta1/projects.locations.operations/cancel) | POST /v3beta1/{name=projects/\*/locations/\*/operations/\*}:cancel  Starts asynchronous cancellation on a long-running operation.                                                              |
| [delete](/translate/docs/reference/rest/v3beta1/projects.locations.operations/delete) | DELETE /v3beta1/{name=projects/\*/locations/\*/operations/\*}  Deletes a long-running operation.                                                                                               |
| [get](/translate/docs/reference/rest/v3beta1/projects.locations.operations/get)       | GET /v3beta1/{name=projects/\*/locations/\*/operations/\*}  Gets the latest state of a long-running operation.                                                                                 |
| [list](/translate/docs/reference/rest/v3beta1/projects.locations.operations/list)     | GET /v3beta1/{name=projects/\*/locations/\*}/operations  Lists operations that match the specified filter in the request.                                                                      |
| [wait](/translate/docs/reference/rest/v3beta1/projects.locations.operations/wait)     | POST /v3beta1/{name=projects/\*/locations/\*/operations/\*}:wait  Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. |

## REST Resource: v3.projects

| Methods                                                                                   |                                                                                                             |
| ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| [detectLanguage](/translate/docs/reference/rest/v3/projects/detectLanguage)               | POST /v3/{parent=projects/\*}:detectLanguage  Detects the language of text within a request.                |
| [getSupportedLanguages](/translate/docs/reference/rest/v3/projects/getSupportedLanguages) | GET /v3/{parent=projects/\*}/supportedLanguages  Returns a list of supported languages for translation.     |
| [romanizeText](/translate/docs/reference/rest/v3/projects/romanizeText)                   | POST /v3/{parent=projects/\*}:romanizeText  Romanize input text written in non-Latin scripts to Latin text. |
| [translateText](/translate/docs/reference/rest/v3/projects/translateText)                 | POST /v3/{parent=projects/\*}:translateText  Translates input text and returns translated text.             |

## REST Resource: v3.projects.locations

| Methods                                                                                               |                                                                                                                                      |
| ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| [adaptiveMtTranslate](/translate/docs/reference/rest/v3/projects.locations/adaptiveMtTranslate)       | POST /v3/{parent=projects/\*/locations/\*}:adaptiveMtTranslate  Translate text using Adaptive MT.                                    |
| [batchTranslateDocument](/translate/docs/reference/rest/v3/projects.locations/batchTranslateDocument) | POST /v3/{parent=projects/\*/locations/\*}:batchTranslateDocument  Translates a large volume of document in asynchronous batch mode. |
| [batchTranslateText](/translate/docs/reference/rest/v3/projects.locations/batchTranslateText)         | POST /v3/{parent=projects/\*/locations/\*}:batchTranslateText  Translates a large volume of text in asynchronous batch mode.         |
| [detectLanguage](/translate/docs/reference/rest/v3/projects.locations/detectLanguage)                 | POST /v3/{parent=projects/\*/locations/\*}:detectLanguage  Detects the language of text within a request.                            |
| [get](/translate/docs/reference/rest/v3/projects.locations/get)                                       | GET /v3/{name=projects/\*/locations/\*}  Gets information about a location.                                                          |
| [getSupportedLanguages](/translate/docs/reference/rest/v3/projects.locations/getSupportedLanguages)   | GET /v3/{parent=projects/\*/locations/\*}/supportedLanguages  Returns a list of supported languages for translation.                 |
| [list](/translate/docs/reference/rest/v3/projects.locations/list)                                     | GET /v3/{name=projects/\*}/locations  Lists information about the supported locations for this service.                              |
| [romanizeText](/translate/docs/reference/rest/v3/projects.locations/romanizeText)                     | POST /v3/{parent=projects/\*/locations/\*}:romanizeText  Romanize input text written in non-Latin scripts to Latin text.             |
| [translateDocument](/translate/docs/reference/rest/v3/projects.locations/translateDocument)           | POST /v3/{parent=projects/\*/locations/\*}:translateDocument  Translates documents in synchronous mode.                              |
| [translateText](/translate/docs/reference/rest/v3/projects.locations/translateText)                   | POST /v3/{parent=projects/\*/locations/\*}:translateText  Translates input text and returns translated text.                         |

## REST Resource: v3.projects.locations.adaptiveMtDatasets

| Methods                                                                                                              |                                                                                                                                                                            |
| -------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [create](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets/create)                             | POST /v3/{parent=projects/\*/locations/\*}/adaptiveMtDatasets  Creates an Adaptive MT dataset.                                                                             |
| [delete](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets/delete)                             | DELETE /v3/{name=projects/\*/locations/\*/adaptiveMtDatasets/\*}  Deletes an Adaptive MT dataset, including all its entries and associated metadata.                       |
| [get](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets/get)                                   | GET /v3/{name=projects/\*/locations/\*/adaptiveMtDatasets/\*}  Gets the Adaptive MT dataset.                                                                               |
| [importAdaptiveMtFile](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets/importAdaptiveMtFile) | POST /v3/{parent=projects/\*/locations/\*/adaptiveMtDatasets/\*}:importAdaptiveMtFile  Imports an AdaptiveMtFile and adds all of its sentences into the AdaptiveMtDataset. |
| [list](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets/list)                                 | GET /v3/{parent=projects/\*/locations/\*}/adaptiveMtDatasets  Lists all Adaptive MT datasets for which the caller has read permission.                                     |

## REST Resource: v3.projects.locations.adaptiveMtDatasets.adaptiveMtFiles

| Methods                                                                                                  |                                                                                                                                                |
| -------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| [delete](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets.adaptiveMtFiles/delete) | DELETE /v3/{name=projects/\*/locations/\*/adaptiveMtDatasets/\*/adaptiveMtFiles/\*}  Deletes an AdaptiveMtFile along with its sentences.       |
| [get](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets.adaptiveMtFiles/get)       | GET /v3/{name=projects/\*/locations/\*/adaptiveMtDatasets/\*/adaptiveMtFiles/\*}  Gets and AdaptiveMtFile                                      |
| [list](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets.adaptiveMtFiles/list)     | GET /v3/{parent=projects/\*/locations/\*/adaptiveMtDatasets/\*}/adaptiveMtFiles  Lists all AdaptiveMtFiles associated to an AdaptiveMtDataset. |

## REST Resource: v3.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.adaptiveMtSentences

| Methods                                                                                                                  |                                                                                                                                                                   |
| ------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [list](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets.adaptiveMtFiles.adaptiveMtSentences/list) | GET /v3/{parent=projects/\*/locations/\*/adaptiveMtDatasets/\*/adaptiveMtFiles/\*}/adaptiveMtSentences  Lists all AdaptiveMtSentences under a given file/dataset. |

## REST Resource: v3.projects.locations.adaptiveMtDatasets.adaptiveMtSentences

| Methods                                                                                                  |                                                                                                                                                |
| -------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| [list](/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets.adaptiveMtSentences/list) | GET /v3/{parent=projects/\*/locations/\*/adaptiveMtDatasets/\*}/adaptiveMtSentences  Lists all AdaptiveMtSentences under a given file/dataset. |

## REST Resource: v3.projects.locations.datasets

| Methods                                                                                |                                                                                                                             |
| -------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| [create](/translate/docs/reference/rest/v3/projects.locations.datasets/create)         | POST /v3/{parent=projects/\*/locations/\*}/datasets  Creates a Dataset.                                                     |
| [delete](/translate/docs/reference/rest/v3/projects.locations.datasets/delete)         | DELETE /v3/{name=projects/\*/locations/\*/datasets/\*}  Deletes a dataset and all of its contents.                          |
| [exportData](/translate/docs/reference/rest/v3/projects.locations.datasets/exportData) | POST /v3/{dataset=projects/\*/locations/\*/datasets/\*}:exportData  Exports dataset's data to the provided output location. |
| [get](/translate/docs/reference/rest/v3/projects.locations.datasets/get)               | GET /v3/{name=projects/\*/locations/\*/datasets/\*}  Gets a Dataset.                                                        |
| [importData](/translate/docs/reference/rest/v3/projects.locations.datasets/importData) | POST /v3/{dataset=projects/\*/locations/\*/datasets/\*}:importData  Import sentence pairs into translation Dataset.         |
| [list](/translate/docs/reference/rest/v3/projects.locations.datasets/list)             | GET /v3/{parent=projects/\*/locations/\*}/datasets  Lists datasets.                                                         |

## REST Resource: v3.projects.locations.datasets.examples

| Methods                                                                             |                                                                                                      |
| ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| [list](/translate/docs/reference/rest/v3/projects.locations.datasets.examples/list) | GET /v3/{parent=projects/\*/locations/\*/datasets/\*}/examples  Lists sentence pairs in the dataset. |

## REST Resource: v3.projects.locations.glossaries

| Methods                                                                          |                                                                                                                                                   |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| [create](/translate/docs/reference/rest/v3/projects.locations.glossaries/create) | POST /v3/{parent=projects/\*/locations/\*}/glossaries  Creates a glossary and returns the long-running operation.                                 |
| [delete](/translate/docs/reference/rest/v3/projects.locations.glossaries/delete) | DELETE /v3/{name=projects/\*/locations/\*/glossaries/\*}  Deletes a glossary, or cancels glossary construction if the glossary isn't created yet. |
| [get](/translate/docs/reference/rest/v3/projects.locations.glossaries/get)       | GET /v3/{name=projects/\*/locations/\*/glossaries/\*}  Gets a glossary.                                                                           |
| [list](/translate/docs/reference/rest/v3/projects.locations.glossaries/list)     | GET /v3/{parent=projects/\*/locations/\*}/glossaries  Lists glossaries in a project.                                                              |
| [patch](/translate/docs/reference/rest/v3/projects.locations.glossaries/patch)   | PATCH /v3/{glossary.name=projects/\*/locations/\*/glossaries/\*}  Updates a glossary.                                                             |

## REST Resource: v3.projects.locations.glossaries.glossaryEntries

| Methods                                                                                          |                                                                                                                         |
| ------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| [create](/translate/docs/reference/rest/v3/projects.locations.glossaries.glossaryEntries/create) | POST /v3/{parent=projects/\*/locations/\*/glossaries/\*}/glossaryEntries  Creates a glossary entry.                     |
| [delete](/translate/docs/reference/rest/v3/projects.locations.glossaries.glossaryEntries/delete) | DELETE /v3/{name=projects/\*/locations/\*/glossaries/\*/glossaryEntries/\*}  Deletes a single entry from the glossary   |
| [get](/translate/docs/reference/rest/v3/projects.locations.glossaries.glossaryEntries/get)       | GET /v3/{name=projects/\*/locations/\*/glossaries/\*/glossaryEntries/\*}  Gets a single glossary entry by the given id. |
| [list](/translate/docs/reference/rest/v3/projects.locations.glossaries.glossaryEntries/list)     | GET /v3/{parent=projects/\*/locations/\*/glossaries/\*}/glossaryEntries  List the entries for the glossary.             |
| [patch](/translate/docs/reference/rest/v3/projects.locations.glossaries.glossaryEntries/patch)   | PATCH /v3/{glossaryEntry.name=projects/\*/locations/\*/glossaries/\*/glossaryEntries/\*}  Updates a glossary entry.     |

## REST Resource: v3.projects.locations.models

| Methods                                                                      |                                                                        |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| [create](/translate/docs/reference/rest/v3/projects.locations.models/create) | POST /v3/{parent=projects/\*/locations/\*}/models  Creates a Model.    |
| [delete](/translate/docs/reference/rest/v3/projects.locations.models/delete) | DELETE /v3/{name=projects/\*/locations/\*/models/\*}  Deletes a model. |
| [get](/translate/docs/reference/rest/v3/projects.locations.models/get)       | GET /v3/{name=projects/\*/locations/\*/models/\*}  Gets a model.       |
| [list](/translate/docs/reference/rest/v3/projects.locations.models/list)     | GET /v3/{parent=projects/\*/locations/\*}/models  Lists models.        |

## REST Resource: v3.projects.locations.operations

| Methods                                                                          |                                                                                                                                                                                           |
| -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [cancel](/translate/docs/reference/rest/v3/projects.locations.operations/cancel) | POST /v3/{name=projects/\*/locations/\*/operations/\*}:cancel  Starts asynchronous cancellation on a long-running operation.                                                              |
| [delete](/translate/docs/reference/rest/v3/projects.locations.operations/delete) | DELETE /v3/{name=projects/\*/locations/\*/operations/\*}  Deletes a long-running operation.                                                                                               |
| [get](/translate/docs/reference/rest/v3/projects.locations.operations/get)       | GET /v3/{name=projects/\*/locations/\*/operations/\*}  Gets the latest state of a long-running operation.                                                                                 |
| [list](/translate/docs/reference/rest/v3/projects.locations.operations/list)     | GET /v3/{name=projects/\*/locations/\*}/operations  Lists operations that match the specified filter in the request.                                                                      |
| [wait](/translate/docs/reference/rest/v3/projects.locations.operations/wait)     | POST /v3/{name=projects/\*/locations/\*/operations/\*}:wait  Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. |

 Send feedback 

Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License. For details, see the Google Developers Site Policies. Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2025-04-30 UTC.

 Need to tell us more?  \[\[\["Easy to understand","easyToUnderstand","thumb-up"\],\["Solved my problem","solvedMyProblem","thumb-up"\],\["Other","otherUp","thumb-up"\]\],\[\["Hard to understand","hardToUnderstand","thumb-down"\],\["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"\],\["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"\],\["Other","otherDown","thumb-down"\]\],\["Last updated 2025-04-30 UTC."\],\[\],\[\]\] 

* ### Products and pricing  
   * See all products  
   * Google Cloud pricing  
   * Google Cloud Marketplace  
   * Contact sales
* ### Support  
   * Community forums  
   * Support  
   * Release Notes  
   * System status
* ### Resources  
   * GitHub  
   * Getting Started with Google Cloud  
   * Code samples  
   * Cloud Architecture Center  
   * Training and Certification
* ### Engage  
   * Blog  
   * Events  
   * X (Twitter)  
   * Google Cloud on YouTube  
   * Google Cloud Tech on YouTube

* About Google
* Privacy
* Site terms
* Google Cloud terms
* Manage cookies
* Our third decade of climate action: join us
* Sign up for the Google Cloud newsletter  Subscribe
* English
* Deutsch
* Español – América Latina
* Français
* Português – Brasil
* 中文 – 简体
* 日本語
* 한국어