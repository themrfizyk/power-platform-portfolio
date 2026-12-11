# Invoice processing

Finance teams need to capture invoice data, associate each invoice with a project and produce a workbook for review.

## Power Platform application

The exported solution includes a Canvas app and six flows. An Outlook trigger receives incoming mail and an AI Builder form-processing action extracts invoice data. SharePoint supports document and record storage. Separate flows handle value calculations, project-code assignment, reminders, record movement and workbook export.

```mermaid
flowchart LR
    Mail["Outlook inbox"] --> OCR["Power Automate and AI Builder"]
    OCR --> Store["SharePoint documents and records"]
    Store --> App["Canvas app"]
    App --> Project["Project coding and value calculations"]
    Project --> XLSX["Excel export"]
```

## Offline demonstration

Run `python demos/invoices.py` from the repository root. The JSON fixture represents three synthetic OCR responses. The demo validates required fields, parses the amount as a decimal and routes invalid rows to review. It writes two worksheets to `out/invoice-review.xlsx`.

| Worksheet | Sample result |
| --- | --- |
| Ready | One invoice with a project code, numeric total and currency. |
| Needs review | One invoice with a missing project code and one with an unreadable total. Each row has a reason. |

The demo starts from a fixture of extracted fields. A live mailbox and an AI Builder model are outside its runtime.
