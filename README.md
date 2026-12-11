# Power Platform portfolio

I build business applications and workflows with Power Apps, Power Automate, Dataverse and SharePoint. These four projects cover invoice capture, laboratory sales operations, document circulation and employee requests.

| Project | Workflow | Explore |
| --- | --- | --- |
| **Invoice Processing** | Incoming invoice → AI Builder extraction → project allocation → Excel export | [Case study and runnable demo](projects/invoice-processing.md) |
| **XYZ Laboratory Operations** | Inquiry and order records → risk assessment, offer generation, agreements and attachments | [Case study and demo download](projects/laboratory-operations.md) |
| **Document Workflow** | Submission and attachments → generated PDF → signed document upload | [Case study](projects/document-workflow.md) |
| **Employee Requests** | Employee request → reminders and calendars → attendance reports and month end | [Case study](projects/employee-requests.md) |

## Try the demos

From the repository root, run these commands with Python 3.11 or newer. The demos use the standard library and write their outputs to `out/`.

```sh
python demos/invoices.py
python demos/offers.py
python -m unittest discover -s tests -v
```

The invoice demo creates an Excel workbook with a review queue. The offer demo creates a sample Markdown offer and returns the same file when rerun with identical input.

The case studies describe capabilities identified in Power Platform solution exports. Their diagrams group the exported components by purpose. The Python demos are standalone examples built for this portfolio and use synthetic records. Their tests exercise the offline examples. Power Platform runtime behavior is unverified.
