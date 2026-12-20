"""aylanex module content for the website: one page per module, with a video per access level.

Wording comes from the aylanex customer help guides and in-app tutorials (docs/help in solutionised/aylanex),
so each point describes what the module does today. Names are as shown in the app (owner, 20 Dec):
Business Risks, Change Management, Immediate Event Notification (IEN). Skill Log is coming soon.
"""

LEVELS = [
    ("my", "My page"),
    ("editor", "Editor"),
    ("admin", "Admin"),
]

MODULES = [
    {
        "slug": "incident-management", "name": "Incident Management", "group": "Safety and incidents",
        "tagline": "Report incidents and follow each one through to closure",
        "purpose": "Keep the report, investigation, evidence and corrective actions for every incident on one record, from the first report to a two-person closure.",
        "levels": {
            "my": ("Everyone who reports", [
                "Report an incident on a form that asks the right questions for each event type",
                "Report from the QR code displayed at your sites",
                "Record injury locations on a body map, only when relevant",
                "Read issued safety alerts in the Safety Alert Library"]),
            "editor": ("Investigators", [
                "Acknowledge a report and take responsibility for it",
                "Work through the Investigation, Root Cause, Corrective Actions, Evidence and Conclusion tabs",
                "Ask someone outside your organisation for further information, with a one-time link",
                "Record a RIDDOR assessment and link the equipment involved",
                "Export incident registers and corrective actions to Excel or CSV"]),
            "admin": ("Incident Management administrators", [
                "Set up incident types and the questions each report asks",
                "Set the escalation matrix: who is told, by incident type and severity",
                "Send safety event alerts to email groups",
                "Review analytics, the dashboard, the calendar and reports",
                "Close incidents with the approval of two different administrators"]),
        },
        "standard": [
            "One record per incident, with a full audit trail",
            "Two-person closure: a closing review, then final approval by a second administrator",
            "Dashboard of safety KPIs, frequency per hours worked and overdue actions",
            "PDF of a full incident, with health information withheld from Editors",
            "Every download recorded"],
        "options": [
            "Incident types and report specifics: the extra questions each type asks, including an injury template",
            "Escalation policy and stages by incident type and severity",
            "Severity definitions and a root-cause catalogue",
            "Reporting QR screen with your footer message, emergency call button and company logo",
            "RIDDOR flags for categories and severities, while the decision stays with the responsible person"],
    },
    {
        "slug": "immediate-event-notification", "name": "Immediate Event Notification (IEN)", "group": "Safety and incidents",
        "tagline": "Send urgent alerts by email and text, and track the response",
        "purpose": "Tell the right groups about a safety event straight away, by email and, where a mobile number is held, by text, then send updates until it is closed.",
        "levels": {
            "my": ("Everyone who sends or receives alerts", [
                "Open the shared alert workspace to send an alert or read a log",
                "Ask recipients to acknowledge an alert",
                "See who received and acknowledged it",
                "Notify an outside contact by text"]),
            "editor": ("Alert coordinators", [
                "Send updates as the situation changes",
                "Start a new alert or continue an active log",
                "Check that people have responded",
                "Close an alert when the event is over"]),
            "admin": ("IEN administrators", [
                "Turn incident types on for alerts",
                "Create and edit notification groups",
                "Record SMS consent for contacts",
                "Manage who can use IEN"]),
        },
        "standard": [
            "Every message logged: when it went, who sent it and how many emails and texts went out",
            "Follow-up updates on the same log",
            "Acknowledgements from recipients"],
        "options": [
            "Which incident types can be alerted",
            "Notification groups, without changing other modules' recipients",
            "Text messages to outside contacts who have given consent"],
    },
    {
        "slug": "crisis-management", "name": "Crisis Management", "group": "Safety and incidents",
        "tagline": "A live workspace for major incidents and exercises",
        "purpose": "Coordinate a major incident or a training exercise in one place: a timed log, tasks, the scene brief, attendance and the next meeting, saved afterwards as a complete record.",
        "levels": {
            "my": ("The crisis team", [
                "Keep the Scribe log as events happen",
                "Prepare the scene handover with M.E.T.H.A.N.E",
                "Record who attends, leaves or changes role",
                "Mark the log as an incident or a training exercise",
                "Notify people from the workspace"]),
            "editor": ("Crisis leads", [
                "Open the live workspace from Crisis operations",
                "Invite remote viewers and check who has joined",
                "Review saved crisis logs and their timelines",
                "See how many crises you had and how long they lasted"]),
            "admin": ("Crisis Management administrators", [
                "Give people access and set their role",
                "Close a crisis when the event is over",
                "Reopen a saved log if it needs correcting"]),
        },
        "standard": [
            "Timed log, task list, scene brief, attendance and the next meeting together",
            "Saved as a complete record when closed",
            "Figures on how many crises you had and how long they lasted",
            "Microphone, speaker and camera checks before a call"],
        "options": [
            "Incident or training classification for each log",
            "Remote viewers invited to the workspace",
            "Notifications sent from the workspace"],
    },
    {
        "slug": "business-risks", "name": "Business Risks", "group": "Risk and change",
        "tagline": "Risk, COSHH and PUWER assessments, read and signed by the right people",
        "purpose": "Write, approve and review risk assessments, including COSHH and PUWER, and make sure the people they apply to read and sign them.",
        "levels": {
            "my": ("Everyone the assessments apply to", [
                "Read the assessments that apply to your work, by site and department",
                "Sign to confirm you have read and understood them",
                "Say if you don't understand, or need to know more",
                "Download the PDF of the exact version you signed"]),
            "editor": ("Assessors", [
                "Start a risk assessment, a COSHH assessment (all 20 sections) or a PUWER assessment",
                "Send assessments for approval, and approve them",
                "Risk dashboard with a residual risk heat map",
                "Risk reports by department, site, rating, hazard or assessor",
                "My work: drafts, items returned to you and reviews due"]),
            "admin": ("Business Risks administrators", [
                "The full risk register, with filters and exports",
                "Keep your risk matrix template",
                "Decide proposals for the hazard library",
                "Approve High residual risks and set reminders",
                "Let an auditor or director read the register without making them an Admin"]),
        },
        "standard": [
            "Read and sign, with follow-up when someone says they don't understand",
            "Review dates, with reminders before an assessment expires",
            "A filed PDF of every approved version",
            "A shared hazard library"],
        "options": [
            "Your own risk matrix, 4×4 or 5×5",
            "Review periods and reminders",
            "Named readers for the risk register, until a date if you choose",
            "The people who look after the hazard library"],
    },
    {
        "slug": "change-management", "name": "Change Management", "group": "Risk and change",
        "tagline": "Raise, approve and follow every change",
        "purpose": "Make sure changes are assessed and approved before they happen, and that the people affected are told.",
        "levels": {
            "my": ("Everyone who raises or is affected by a change", [
                "Raise a change: what, who, when and how big",
                "Follow your own changes, and see why one was returned or rejected",
                "Read the changes in your department",
                "Read and respond to approved changes you are named on"]),
            "editor": ("Change coordinators", [
                "The change register of every change you can see",
                "Send a change for approval, return it or approve it",
                "Record a regulator's approval",
                "Start, close and reopen changes",
                "KPIs on how change is going"]),
            "admin": ("Change Management administrators", [
                "Dashboard and KPIs across the organisation",
                "Registers of every change",
                "Name the key approvers",
                "Set the regulator setting and KPI targets"]),
        },
        "standard": [
            "Minor and major changes, including emergency changes",
            "Approved changes sent to the people and departments named on them",
            "The procedures a change affects, linked from the change",
            "Retention shown on each change"],
        "options": [
            "Change types, approval routes and risk bands",
            "The drop-down lists people choose from",
            "Key approvers and regulator approval",
            "KPI targets"],
    },
    {
        "slug": "compliance-monitoring", "name": "Compliance Monitoring", "group": "Compliance and documents",
        "tagline": "Know what you must comply with, and show it",
        "purpose": "Keep a register of your obligations, plan the year's checks, record what they find and track the actions that put things right.",
        "levels": {
            "my": ("Obligation owners and checkers", [
                "See the obligations you own and when the next check is due",
                "Record the checks assigned to you, with evidence",
                "Work on the actions you own",
                "Sign off tasks issued to you"]),
            "editor": ("Compliance coordinators", [
                "The obligations register",
                "The audit programme: the year's checks",
                "Findings and actions: raise, verify and close them",
                "Link a document, an ISO clause or an equipment category",
                "Dashboard and reports"]),
            "admin": ("Compliance Monitoring administrators", [
                "Each department's KPIs, with Green, Amber and Red thresholds",
                "Set up each department's categories, areas and retention",
                "Bring in a department's register from Excel",
                "Give an external auditor time-limited access, and see what they looked at",
                "Check that the audit log has not been tampered with"]),
        },
        "standard": [
            "Reminders before checks are due",
            "Annual review and declaration, then the programme rolls into the next year",
            "Evidence attached to each check",
            "A tamper-evident audit log"],
        "options": [
            "When people are reminded",
            "Your own action sources, and Status and Source options",
            "Department categories, areas and retention",
            "External auditor access with an end date"],
    },
    {
        "slug": "doculibrary", "name": "DocuLibrary", "group": "Compliance and documents",
        "tagline": "Controlled documents, approved, issued and acknowledged",
        "purpose": "Your controlled document library: every new version goes through approval, is published and can be issued to the staff who must read and acknowledge it.",
        "levels": {
            "my": ("Everyone", [
                "See documents to read and acknowledge, and those done, overdue or withdrawn",
                "Respond by the read-by date",
                "Browse published documents in My Library"]),
            "editor": ("Document owners", [
                "Start a controlled document with Send Document",
                "Workflow: controlled documents, records register, management reviews and approval inbox",
                "Organise categories and documents in the Tree",
                "Add new versions and download masters",
                "See who has acknowledged a document"]),
            "admin": ("DocuLibrary administrators", [
                "Compliance dashboard: active documents, pending approvals, overdue reviews and acknowledgements",
                "See which clauses of a standard have a document",
                "Departments, standard workflows and the master chapter list",
                "Issue a document to a saved audience"]),
        },
        "standard": [
            "Version control, with approval before publishing",
            "Read and acknowledge, with each response and its time recorded",
            "Management reviews and a records register",
            "Scheduled reviews and record retention"],
        "options": [
            "Standard workflows you set up once",
            "Departments and document categories",
            "The master chapter list",
            "Saved audiences for issuing documents"],
    },
    {
        "slug": "equipment-management", "name": "Equipment Management", "group": "Assets and environment",
        "tagline": "Equipment, PPE and vehicles, maintained and accounted for",
        "purpose": "Keep a record of the equipment, PPE and vehicles you look after: what each item is, where it is, its status, its maintenance and its history.",
        "levels": {
            "my": ("Everyone who uses the records", [
                "The equipment register and asset records",
                "PPE records",
                "Vehicle records and maintenance",
                "Documents linked to equipment",
                "Reports on status, maintenance and upcoming work"]),
            "editor": ("Equipment managers", [
                "Add and update records",
                "Equipment, PPE and vehicle archives",
                "Restore a unit when it returns to use"]),
            "admin": ("Equipment Management administrators", [
                "Preferences and the asset areas shown",
                "Maintenance types, outcomes, status types and warnings",
                "Sites, locations and storage structure",
                "Who gets the email listing overdue items"]),
        },
        "standard": [
            "Maintenance due and overdue at a glance",
            "History kept for archived items",
            "Search, filters, reports and printing"],
        "options": [
            "Maintenance types, outcomes and warning settings",
            "Locations and storage structure",
            "Overdue email recipients",
            "The asset areas people see"],
    },
    {
        "slug": "carbon-measurement", "name": "Carbon Measurement", "group": "Assets and environment",
        "tagline": "Measure and report your carbon footprint",
        "purpose": "Record the activity figures behind your carbon footprint, including readings from suppliers, and report your emissions.",
        "levels": {
            "my": ("People who enter readings", [
                "Enter monthly readings for your department",
                "Review readings from approved outside groups",
                "Reports of emissions for a chosen period, with downloads",
                "SECR figures, targets and intensity"]),
            "editor": ("Site editors", [
                "Each site's details and overview notes",
                "See who changed a site's details"]),
            "admin": ("Carbon Measurement administrators", [
                "Greenhouse gas factor versions, and when they apply",
                "Assign factors to departments",
                "Outside reporting groups and their schedule",
                "Base year and reduction targets",
                "Scope 3 category 3 assignment"]),
        },
        "standard": [
            "Readings from departments and approved suppliers",
            "Emissions worked out from the factors you choose",
            "Refrigerant events",
            "Evidence attached to readings"],
        "options": [
            "Factor versions, including the UK government (DESNZ) sets",
            "Measurables for each site and department",
            "How often suppliers report",
            "Base year and reduction targets"],
    },
]

SKILL_LOG = {
    "slug": "skill-log", "name": "Skill Log",
    "tagline": "Training management",
    "purpose": "See the training each person must hold, whether it is valid, and when it runs out.",
    "points": [
        "Each required course shows Valid, Expiring, Expired, Missing or Not yet due",
        "Expiring means it runs out within 30 days, so renewals can be arranged in time",
        "Department managers see their department's training in a matrix",
    ],
}

PLATFORM_STANDARD = [
    "Access Centre: people, departments, sites and module access",
    "Quarterly access reviews and a record of every change",
    "Your own hosted environment on Microsoft Azure in the UK",
    "Help for every page, and guided tours",
    "Group hub and multi-site roll-up",
    "Data export",
    "A Trust and compliance page in the product",
]

PLATFORM_OPTIONS = [
    ("Sign-in", "Microsoft single sign-on with your organisation's own rules, or a password with two-step verification."),
    ("Modules", "Choose the modules you need, and add more later."),
    ("Levels", "Give each person My page, Editor or Admin access in each module."),
    ("Email groups", "Set up email groups once and use them across modules."),
]
