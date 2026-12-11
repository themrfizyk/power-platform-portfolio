# XYZ Laboratory Operations

A laboratory sales team needs to keep inquiries, orders, risks, offers, agreements and supporting files connected throughout the process.

## Power Platform application

The reviewed solution export, version 1.0.1.5, includes a Canvas app, 27 Dataverse table components and 16 Power Automate flows. The app covers inquiry creation from orders, risk assessment, offer version history, and attachment and agreement handling. Flows use SharePoint for files, Word Online for offer documents, Excel Online for risk assessment export and Outlook for offer or agreement dispatch.

```mermaid
flowchart LR
    App["Canvas app"] --> Data["Dataverse inquiries and orders"]
    App --> Flow["Power Automate"]
    Data --> History["Offer version history"]
    Flow --> Risk["Risk assessment and Excel export"]
    Flow --> Docs["SharePoint documents and agreements"]
    Flow --> Offer["Word offer generation"]
    Offer --> Dispatch["Offer or agreement dispatch"]
```

The solution inventory and workflow definitions were inspected statically. The downloadable portfolio example uses fictional data and runs offline.

## Download and run the XYZ demo

[Download the XYZ Laboratory demo ZIP](../demos/xyz-laboratory-demo.zip), extract it and run this command from the extracted directory with Python 3.11 or newer:

```sh
python demos/offers.py
```

The demo reads a fictional inquiry, validates quantities and unit prices, and writes an itemized Markdown offer under `out/`. The sample totals **645.00 PLN**. An identical rerun returns the same file. A change to a quantity or price produces a different file.

The ZIP includes the Python demo, the synthetic inquiry, instructions and a sample result. It requires the Python standard library and runs without a Power Platform account.
