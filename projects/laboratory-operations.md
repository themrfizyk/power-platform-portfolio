# Laboratory operations

Laboratory sales work brings together inquiry and order records, risk assessments, offers, agreements and supporting files.

## Power Platform application

The exported solution contains a Canvas app, 22 table components and 15 flows. Dataverse holds business records. The flows include inquiry creation from an order, risk assessment, attachment and agreement uploads, Word-based offer generation, an offer dispatch operation and an Excel export. The document operations use SharePoint and the dispatch operation references Outlook.

```mermaid
flowchart LR
    App["Canvas app"] --> Data["Dataverse records"]
    App --> Flow["Power Automate"]
    Flow --> Risk["Risk assessment"]
    Risk --> Data
    Flow --> Docs["SharePoint files"]
    Flow --> Offer["Word offer generation"]
    Flow --> Export["Excel export"]
```

## Offline demonstration

Run `python demos/offers.py` from the repository root. The synthetic inquiry becomes an itemized Markdown offer in `out/`. The demo calculates line totals and the grand total using decimal arithmetic. It fingerprints the normalized input so an identical rerun returns the same file. A change to quantities or prices produces a new file.

The demo generates a local Markdown document. The export’s Word template and email dispatch remain part of the application described above.
