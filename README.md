# Power Platform portfolio

I am a Microsoft Power Platform engineer and consultant working on application design, enterprise integrations and technical delivery. My current financial-services work covers Power Pages, Dataverse, customer search and insurance-offer workflows. Earlier engagements include application development, automation, reporting, workshops and operational support.

## Explore the portfolio

- [Banking and insurance portal](projects/banking-insurance-portal.md) · Power Pages, Dataverse, REST and telemetry
- [Project index](projects/README.md) · five case studies and two runnable examples
- [Skills and technology](skills/skills-matrix.md) · capability, project context and verification limits
- [Architecture](architecture/README.md) · links to the solution diagrams
- [Engineering practices](engineering/README.md) · ALM, testing, security and AI-assisted development
- [Professional references](recommendations/README.md) · anonymized themes
- [Contact via LinkedIn](https://www.linkedin.com/in/sebastian-%C5%82azik-074727170/)

## Demos and case studies

| Project | Workflow | Explore |
| --- | --- | --- |
| **Invoice Processing** | Incoming invoice → AI Builder extraction → project allocation → Excel export | [Case study and runnable demo](projects/invoice-processing.md) |
| **Laboratory Operations** | Inquiry and order records → risk assessment, offer generation, agreements and attachments | [Case study and runnable demo](projects/laboratory-operations.md) |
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
