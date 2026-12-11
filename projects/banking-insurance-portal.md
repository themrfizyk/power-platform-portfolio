# Banking and insurance portal

Support customer search and insurance offer processes through reusable portal logic and integrations.

### Architecture

Power Pages, Dataverse, Power Automate, JavaScript, Liquid, FetchXML, Dataverse Web API and REST services. Application Insights supports telemetry.

### Functional scope

Customer search, offer calculation and retrieval, reusable web components, input validation, troubleshooting and rollout support.

### Business value

Supports consistent customer and offer handling across business templates and improves diagnostic visibility.

### Evidence and status

Implementation and release support reported in CV; rollout and formal acceptance not independently verified.

### Architecture overview

```mermaid
flowchart LR
  Pages["Power Pages and reusable components"] --> Data["Dataverse customer and offer context"]
  Pages --> Flow["Power Automate offer workflows"]
  Flow --> Services["REST service integration"]
  Flow --> Validation["Input validation and error handling"]
  Pages --> Insights["Application Insights telemetry"]
```

### Contribution

Reviewed implementation options, dependencies and component reuse. Built portal logic with JavaScript, Liquid and Dataverse queries. Supported integration troubleshooting, technical estimation and release coordination.

The diagram summarizes responsibilities described in professional records. Connector bindings, customer information and service contracts are omitted.
