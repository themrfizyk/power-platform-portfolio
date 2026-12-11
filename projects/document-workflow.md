# Document workflow

A submission moves through several document states. The app needs to keep uploaded supporting files, generated PDFs and signed documents associated with the submission.

## Power Platform application

The exported solution includes a Canvas app and ten flows. It has dedicated operations for creating attachment folders, uploading and removing files, generating or converting PDFs, and uploading signed PDFs. List changes can trigger notifications. The exported connectors include SharePoint, OneDrive for Business and Outlook.

```mermaid
flowchart LR
    App["Canvas app"] --> Submission["SharePoint submission"]
    App --> Attachments["Supporting files"]
    Submission --> PDF["Generate or convert PDF"]
    PDF --> Signed["Upload signed version"]
    Submission --> Notifications["Notifications on record changes"]
```

## Example review scenario

Create a fictional inspection submission with one supporting file. Generate the PDF and later attach the signed version. Check that the generated document, signed document and supporting file remain associated with the submission, and that status notifications correspond to the intended record change.

This is a walkthrough for a future sandbox demonstration. It describes the expected checks for the scenario.
