# LIC Policy Management CRM - Specification Document

## 1. Project Overview

**Project Name:** LIC Policy Management CRM
**Project Type:** Web Application (Data Management System)
**Core Functionality:** A digital system for LIC agents to track client details, policy statuses, premium due dates, and maturity information.
**Target Users:** LIC Agents (specifically for the user's father)

---

## 2. Technology Stack

- **Backend:** Python with SQLite (built-in)
- **Frontend:** Streamlit (Python web framework)
- **Database:** SQLite (local, file-based)
- **Python Version:** 3.8+

---

## 3. Database Models

### 3.1 Clients Table

| Field | Type | Description |
|-------|------|-------------|
| client_id | INTEGER PRIMARY KEY | Auto-increment ID |
| name | TEXT NOT NULL | Client's full name |
| phone | TEXT | Contact number |
| email | TEXT | Email address |
| date_of_birth | DATE | Date of birth |
| address | TEXT | Residential address |
| created_at | DATETIME | Record creation timestamp |

### 3.2 Policies Table

| Field | Type | Description |
|-------|------|-------------|
| policy_number | TEXT PRIMARY KEY | Unique policy identifier |
| client_id | INTEGER FK | References Clients table |
| plan_name | TEXT | LIC plan name/table number |
| sum_assured | REAL | Sum assured amount |
| premium_amount | REAL | Premium amount |
| premium_frequency | TEXT | Monthly/Quarterly/Half-Yearly/Yearly |
| doc | DATE | Date of Commencement |
| maturity_date | DATE | Policy maturity date |
| last_premium_paid_date | DATE | Last premium paid date |
| created_at | DATETIME | Record creation timestamp |

---

## 4. Core Functionality & Logic

### 4.1 Premium Due Date Calculation

Based on Date of Commencement (DOC) and Premium Frequency:
- **Monthly:** Next due = DOC + 1 month, then +1 month each time
- **Quarterly:** Next due = DOC + 3 months, then +3 months each time
- **Half-Yearly:** Next due = DOC + 6 months, then +6 months each time
- **Yearly:** Next due = DOC + 12 months, then +12 months each time

### 4.2 Status Calculation Logic

| Status | Condition |
|--------|-----------|
| **Active** | Premium paid up to date (last paid date >= next due date - grace period) |
| **Grace Period** | Next premium due date passed but within 30 days |
| **Lapsed** | Premium overdue past 30 days of due date |
| **Matured** | Current date > Maturity Date |

### 4.3 Grace Period Rules
- Standard grace period: 30 days from due date
- Status changes: Due → Grace (day 1-30) → Lapsed (day 31+)

---

## 5. UI/UX Specification

### 5.1 Layout Structure

**Navigation:** Sidebar with menu items:
- Dashboard
- Add Client
- Add Policy
- View All Clients
- View All Policies
- Search

**Color Theme:**
- Primary: Deep Navy Blue (#1a365d)
- Secondary: Gold/Amber (#d69e2e) - LIC brand color
- Success/Active: Green (#38a169)
- Warning/Grace: Orange (#dd6b20)
- Danger/Lapsed: Red (#e53e3e)
- Matured: Purple (#805ad5)
- Background: Light Gray (#f7fafc)
- Card Background: White (#ffffff)

**Typography:**
- Font: System default (clean sans-serif)
- Headings: Bold, larger sizes
- Body: Regular weight

### 5.2 Dashboard View

**Summary Cards (Top Row):**
- Total Clients (count)
- Total Policies (count)
- Total Sum Assured (currency format)
- Active Policies (count)

**Quick Alerts Section:**

*Upcoming Premiums (Next 30 days):*
- List policies with due dates in next 30 days
- Show: Client Name, Policy Number, Due Date, Amount

*Lapsed Policies:*
- List all lapsed policies needing follow-up
- Show: Client Name, Policy Number, Days Overdue

*Upcoming Maturities (Next 60 days):*
- List policies maturing soon
- Show: Client Name, Policy Number, Maturity Date, Sum Assured

### 5.3 Add/Edit Records

**Add Client Form:**
- Name (required)
- Phone (optional)
- Email (optional)
- Date of Birth (optional)
- Address (optional)

**Add Policy Form:**
- Select Client (dropdown from existing clients)
- Policy Number (required, unique)
- Plan Name/Table No. (required)
- Sum Assured (required)
- Premium Amount (required)
- Premium Frequency (dropdown: Monthly, Quarterly, Half-Yearly, Yearly)
- Date of Commencement (required)
- Maturity Date (required)

### 5.4 Search/Filter

**Search Bar:**
- Search by client name
- Search by policy number

**Filter Options:**
- Filter by status: All, Active, Grace Period, Lapsed, Matured

**Results Display:**
- Tabular format with sortable columns

---

## 6. Acceptance Criteria

1. **Database:** SQLite database creates successfully with proper schema
2. **Client Management:** Can add, view, edit, and delete clients
3. **Policy Management:** Can add, view, and delete policies linked to clients
4. **Premium Calculation:** Next premium due dates calculated correctly
5. **Status Tracking:** Policies correctly categorized as Active/Grace/Lapsed/Matured
6. **Dashboard:** Shows accurate summary statistics
7. **Alerts:** Shows correct upcoming premiums, lapsed policies, and maturities
8. **Search:** Can find clients by name and policies by policy number
9. **Filter:** Can filter policies by status
10. **Data Persistence:** All data saved to SQLite and persists between sessions

---

## 7. File Structure

```
lic-crm/
├── app.py          # Main Streamlit application
├── database.py     # Database initialization and functions
├── requirements.txt # Python dependencies
└── README.md      # Instructions to run
```

---

## 8. How to Run

1. Install dependencies: `pip install streamlit pandas`
2. Run the app: `streamlit run app.py`
3. Open browser at: `http://localhost:8501`