# TravelRescue – Travel Disruption & Recovery Management Platform

## 1. Project Overview

TravelRescue is a web-based travel disruption management platform designed to help manage flight disruptions through centralized case reporting, priority classification, recovery tracking, and operational monitoring.

The platform provides a structured approach to handling disruptions such as flight cancellations, delays, missed connections, and baggage issues.

## 2. Business Problem

Flight disruptions can create difficulties for travellers and customer support teams. Managing these incidents through fragmented processes can result in delayed responses, poor coordination, and limited visibility into recovery progress.

TravelRescue addresses this problem by providing a centralized platform to record, prioritize, monitor, and manage disruption cases.

## 3. Project Objectives

- Centralize travel disruption reporting.
- Automatically prioritize cases using predefined business rules.
- Improve visibility into case status and recovery actions.
- Track refund statuses.
- Provide operational insights through a dashboard.

## 4. Key Features

- **Disruption Reporting:** Capture traveller, booking, flight, and disruption details.
- **Automated Case Prioritization:** Classify cases as Critical, High, Medium, or Low.
- **Case Management:** View cases and update their status.
- **Recovery Tracking:** Record recovery options for affected travellers.
- **Refund Monitoring:** Track refund progress.
- **Operations Dashboard:** Display case statistics, priority distribution, disruption types, and recent cases.
- **SQL Analysis:** Analyze disruption trends and operational metrics.

## 5. Business Rules

| Condition | Priority |
|---|---|
| Cancellation with connecting journey | Critical |
| Missed connection with connecting journey | Critical |
| Delay of 3 hours or more | High |
| Cancellation without connecting journey | High |
| Delay of 1 to less than 3 hours | Medium |
| Baggage disruption | Medium |
| Delay below 1 hour without connecting impact | Low |

*Priority classification is intended for operational triage, not compensation eligibility.*

## 6. Technology Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **Query Language:** SQL
- **Frontend:** HTML, CSS, JavaScript
- **Visualization:** Chart.js
- **Development Environment:** Visual Studio Code

## 7. Project Structure

```text
TravelRescue/
│
├── app.py
├── database.py
├── travelrescue.db
├── analysis.sql
├── requirements.txt
├── README.md
│
├── templates/
├── static/
│
└── docs/
    ├── BRD.md
    ├── FRD.md
    ├── process_flow.md
    └── database_schema.md
```

## 8. Installation and Execution

### Prerequisites
- Python 3.x
- Visual Studio Code

### Steps

1. Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory.

```bash
cd TravelRescue
```

3. Create a virtual environment.

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows.

```powershell
venv\Scripts\activate
```

5. Install dependencies.

```bash
pip install -r requirements.txt
```

6. Initialize the database if it has not already been created.

```bash
python database.py
```

7. Start the Flask application.

```bash
python app.py
```

8. Open the application in your browser at:

```text
http://127.0.0.1:5000/
```

## 9. SQL Analysis

SQL queries are used to analyze:

- Cases grouped by priority.
- Disruption type distribution.
- Critical unresolved cases.
- Pending refunds.
- Average delay by disruption type.
- Case status distribution.

Refer to `analysis.sql` for the queries.

## 10. Project Documentation

Additional documentation is available in the `docs/` folder:

- Business Requirements Document (BRD)
- Functional Requirements Document (FRD)
- Business Process Flow
- Database Schema

## 11. Scope and Limitations

- The application uses sample/synthetic data.
- Live airline flight feeds are not integrated.
- Actual ticket booking is not supported.
- Refund processing is not automated.
- Recovery actions are recorded manually.

## 12. Future Enhancements

- Integrate live airline flight status APIs.
- Introduce automated notifications for travellers.
- Add role-based access for different stakeholders.
- Implement advanced disruption trend analysis.
- Integrate real-time recovery recommendations.

---

**Project:** TravelRescue  
**Category:** Business Analysis | Data Analysis | Web Application Development