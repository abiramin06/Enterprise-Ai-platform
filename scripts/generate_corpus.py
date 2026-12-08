import csv
from pathlib import Path

import fitz
from docx import Document


BASE_DIR = Path(__file__).resolve().parents[1]
CORPUS_DIR = BASE_DIR / "data" / "raw" / "documents" / "corpus"

# Each document has a title, department, purpose and operational guidance.
documents = [
    ("Employee Attendance Policy", "HR", "employee attendance", "Employees must record their working hours through the attendance portal. Managers review attendance exceptions weekly.", "Repeated attendance violations must be reported to HR."),
    ("Leave Management Policy", "HR", "employee leave", "Employees should submit planned leave requests at least three working days in advance. Emergency leave must be reported to the manager.", "HR maintains the approved leave balance."),
    ("Employee Onboarding Guide", "HR", "new employee onboarding", "New employees complete identity verification, policy acknowledgement and department orientation during onboarding.", "The HR team tracks incomplete onboarding tasks."),
    ("Performance Review Process", "HR", "employee performance", "Managers evaluate employees using agreed goals, delivery quality, collaboration and professional development.", "Employees may request a review discussion with HR."),
    ("Workplace Conduct Policy", "HR", "professional workplace behaviour", "Employees must communicate respectfully and protect confidential company information.", "Misconduct concerns should be reported to HR."),
    ("Training and Development Policy", "HR", "employee learning", "Employees can request role-related training through their department manager. Training outcomes should be documented.", "HR reviews training participation quarterly."),
    ("Remote Work Guidelines", "HR", "remote working", "Remote employees must remain available during agreed working hours and follow company data security requirements.", "Managers handle remote-work exceptions."),
    ("Employee Exit Procedure", "HR", "employee separation", "Employees must complete knowledge transfer, return company property and obtain clearance before their final working day.", "HR coordinates the exit checklist."),
    ("Recruitment Procedure", "HR", "candidate recruitment", "Hiring teams document role requirements, interview feedback and selection decisions consistently.", "Final offers require authorized approval."),
    ("Employee Grievance Process", "HR", "employee concerns", "Employees may submit workplace concerns confidentially through the HR grievance process.", "HR records and reviews each reported concern."),
    ("Payroll Processing Guidelines", "Finance", "monthly payroll", "Payroll uses approved attendance, salary and deduction records. Changes must be verified before processing.", "Payroll discrepancies are escalated to finance."),
    ("Expense Reimbursement Policy", "Finance", "employee expenses", "Employees submit itemized receipts and business reasons for eligible expenses.", "Managers approve claims before finance processing."),
    ("Invoice Processing Procedure", "Finance", "supplier invoices", "Invoices are checked against purchase orders, supplier details and delivery records before payment.", "Mismatches are returned for clarification."),
    ("Budget Approval Policy", "Finance", "department budgets", "Departments submit spending requests with cost estimates and business justification.", "Requests above delegated limits require senior approval."),
    ("Financial Record Retention", "Finance", "financial records", "Financial records must be stored in approved locations with restricted access and traceable updates.", "Finance manages retention and audit requests."),
    ("Customer Complaint Handling", "Support", "customer complaints", "Support agents record the complaint, verify customer details and assign the correct issue category.", "Unresolved complaints are escalated to the support lead."),
    ("Support Ticket Priority Guide", "Support", "ticket prioritization", "Critical service outages receive urgent attention. Routine questions follow the standard support queue.", "The support lead reviews priority disputes."),
    ("Refund Request Procedure", "Support", "customer refunds", "Refund requests require transaction verification and review against the refund policy.", "Exceptions require finance approval."),
    ("Customer Escalation Policy", "Support", "customer escalation", "Agents escalate unresolved issues with a summary of actions already attempted.", "The escalation owner updates the customer on progress."),
    ("Service Level Agreement", "Support", "support response times", "Support teams monitor response and resolution targets based on ticket priority and service commitments.", "Missed targets are reviewed by the service manager."),
    ("Customer Feedback Process", "Support", "customer feedback", "Feedback is categorized by product, service quality and recurring concerns.", "Product and support leads review recurring trends."),
    ("Knowledge Base Maintenance", "Support", "support documentation", "Knowledge articles must have an owner, review date and clear troubleshooting steps.", "Outdated articles are flagged for revision."),
    ("Customer Data Correction", "Support", "customer record updates", "Customer record corrections require identity verification and a documented reason.", "Sensitive changes require authorized review."),
    ("Product Return Procedure", "Support", "product returns", "Return requests are checked against purchase details, product condition and applicable return terms.", "Exceptions are referred to the operations team."),
    ("Sales Lead Management", "Sales", "sales leads", "Sales representatives record lead source, customer needs, contact history and next action.", "Inactive leads are reviewed during pipeline meetings."),
    ("Sales Pipeline Review", "Sales", "sales opportunities", "Opportunities are tracked by stage, expected value, probability and planned closing date.", "Managers investigate stalled opportunities."),
    ("Discount Approval Policy", "Sales", "customer discounts", "Discount requests must include deal value, commercial justification and expected margin impact.", "Discounts beyond delegated limits require approval."),
    ("Customer Renewal Process", "Sales", "contract renewals", "Renewal teams review contract dates, customer usage and outstanding service issues before contacting customers.", "At-risk renewals are escalated to account managers."),
    ("Sales Forecast Guidelines", "Sales", "revenue forecasting", "Forecasts use documented opportunity stages and realistic expected closing dates.", "Managers compare forecasts with actual results."),
    ("Account Management Procedure", "Sales", "customer accounts", "Account managers maintain current contacts, business needs, commitments and review notes.", "Major account risks are escalated to sales leadership."),
    ("Data Access Control Policy", "IT", "system access", "Access is granted according to job responsibilities and the principle of least privilege.", "Managers approve access requests."),
    ("Password Security Guidelines", "IT", "password security", "Employees must use strong unique passwords and must never share authentication credentials.", "Suspected credential exposure must be reported immediately."),
    ("Incident Response Procedure", "IT", "security incidents", "Security incidents must be recorded with affected systems, observed symptoms and containment actions.", "The security team coordinates incident response."),
    ("Backup and Recovery Policy", "IT", "data backups", "Critical business data is backed up on a defined schedule and recovery procedures are tested.", "Failed backups are reported to IT operations."),
    ("Software Change Management", "IT", "software releases", "Changes require documentation, testing, review and an approved deployment plan.", "Emergency changes receive retrospective review."),
    ("Vendor Management Policy", "Operations", "supplier management", "Vendors are evaluated on service quality, reliability, security and contractual compliance.", "Renewal decisions are documented by procurement."),
    ("Purchase Request Procedure", "Operations", "purchasing", "Purchase requests include item descriptions, quantities, estimated costs and business justification.", "Procurement verifies approvals before ordering."),
    ("Inventory Control Guidelines", "Operations", "inventory management", "Inventory movements must be recorded with item identifiers, quantities and transaction dates.", "Discrepancies are investigated by operations."),
    ("Business Continuity Plan", "Operations", "business continuity", "Teams identify critical services, backup responsibilities and recovery priorities.", "Continuity plans are reviewed periodically."),
    ("Document Retention Policy", "Operations", "document management", "Business documents must have clear ownership, controlled access and appropriate retention periods.", "Document owners review outdated records."),
]

# 15 TXT + 15 PDF + 10 DOCX = 40 unique documents.
format_groups = [
    ("txt", documents[:15]),
    ("pdf", documents[15:30]),
    ("docx", documents[30:40]),
]

def build_content(item):
    title, department, purpose, guidance, escalation = item

    return f"""
{title}

Department: {department}

Purpose:
This document explains the company's process for {purpose}.

Policy and Procedure:
{guidance}

Responsibilities:
The {department} department is responsible for maintaining the process
and ensuring that employees follow the documented requirements.

Escalation:
{escalation}

Review:
The responsible department should review this guidance periodically
and update it when business requirements change.
""".strip()


def save_txt(path, content):
    path.write_text(content, encoding="utf-8")


def save_pdf(path, content):
    pdf = fitz.open()
    page = pdf.new_page()

    page.insert_textbox(
        fitz.Rect(50, 50, 550, 780),
        content,
        fontsize=10,
        fontname="helv",
        lineheight=1.5,
    )

    pdf.save(path)
    pdf.close()


def save_docx(path, content):
    doc = Document()

    lines = content.splitlines()

    doc.add_heading(lines[0], level=1)

    for line in lines[1:]:
        if line.strip():
            doc.add_paragraph(line)

    doc.save(path)


def generate_documents():
    for extension, items in format_groups:
        folder = CORPUS_DIR / extension
        folder.mkdir(parents=True, exist_ok=True)

        for index, item in enumerate(items, start=1):
            filename = f"{extension}_document_{index:02d}.{extension}"
            path = folder / filename
            content = build_content(item)

            if extension == "txt":
                save_txt(path, content)
            elif extension == "pdf":
                save_pdf(path, content)
            elif extension == "docx":
                save_docx(path, content)

    print("Generated 40 text-based business documents.")


def generate_csv_documents():
    folder = CORPUS_DIR / "csv"
    folder.mkdir(parents=True, exist_ok=True)

    topics = [
        ("Attendance", "HR", "Attendance exceptions must be reviewed by managers."),
        ("Leave", "HR", "Leave requests require manager approval."),
        ("Payroll", "Finance", "Payroll changes require verified employee records."),
        ("Invoices", "Finance", "Invoices must match purchase documentation."),
        ("Complaints", "Support", "Customer complaints must have an assigned owner."),
        ("Tickets", "Support", "Ticket priority determines the response workflow."),
        ("Sales", "Sales", "Sales opportunities require a next action."),
        ("Renewals", "Sales", "Renewals should be reviewed before contract expiry."),
        ("Security", "IT", "Security incidents must be reported promptly."),
        ("Inventory", "Operations", "Inventory movements must be recorded accurately."),
    ]

    for index, (topic, department, guidance) in enumerate(topics, start=1):
        path = folder / f"csv_document_{index:02d}.csv"

        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "record_id",
                    "topic",
                    "department",
                    "status",
                    "guidance",
                ],
            )

            writer.writeheader()

            for row_number in range(1, 6):
                writer.writerow({
                    "record_id": f"{topic.upper()}-{row_number:03d}",
                    "topic": topic,
                    "department": department,
                    "status": [
                        "Active",
                        "Under Review",
                        "Approved",
                        "Pending",
                        "Completed",
                    ][row_number - 1],
                    "guidance": guidance,
                })

    print("Generated 10 CSV business documents.")


if __name__ == "__main__":
    generate_documents()
    generate_csv_documents()
    print("Corpus generation completed.")