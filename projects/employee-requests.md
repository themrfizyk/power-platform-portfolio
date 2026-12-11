# Employee requests and attendance

An operations team needs a common workflow for requests, attendance records and month-end reporting.

## Power Platform application

The exported solution includes a Canvas app and ten flows. SharePoint operations handle records and files. Outlook operations send reminders or update a calendar. Separate flows save attendance, generate requests and attendance reports, calculate leave days and handle month-end closing.

```mermaid
flowchart LR
    App["Canvas app"] --> Requests["SharePoint request and attendance records"]
    Requests --> Reports["Request and attendance reports"]
    Requests --> Month["Month-end workflow"]
    Requests --> Office["Outlook reminders and calendar"]
```

## Example review scenario

Use a fictional employee and a synthetic month of attendance. Record a leave request, verify the expected dates in the report, then run the month-end process in a sandbox. Check the treatment of date boundaries and incomplete attendance records before approving the report.

The two supplied exports contained identical Canvas and flow files. The later export also updates the Canvas connection-reference metadata.
