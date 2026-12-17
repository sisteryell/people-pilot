from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.server import Settings
from typing import List, Dict, Optional
from hrms import *
from utils import seed_services
from emails import EmailSender
import os
from dotenv import load_dotenv
load_dotenv()
from datetime import datetime, timedelta

Settings.model_rebuild()

email_sender = EmailSender(
        smtp_server="smtp.gmail.com",
        port=587,
        username=os.getenv("CB_EMAIL"),
        password=os.getenv("CB_EMAIL_PWD"),
        use_tls=True
    )

mcp = FastMCP("people-pilot")

employee_manager = EmployeeManager()
leave_manager = LeaveManager()
meeting_manager = MeetingManager()
ticket_manager = TicketManager()

seed_services(employee_manager, leave_manager, meeting_manager, ticket_manager)

# mcp has following 3 things
#1. tools
#2. resources (knowledge)
#3. prompt
# we are going to use tools and prompt here

@mcp.tool()
def add_employee(emp_name: str, manager_id: str, email: str) -> str:
    """
    Add a new employee to the HRMS system.
    :param emp_name: Employee name
    :param manager_id: Manager ID (optional)
    :return: Confirmation message

    """
    emp = EmployeeCreate(
        emp_id = employee_manager.get_next_emp_id(),
        name = emp_name,
        manager_id = manager_id,
        email = email,
    )
    # Add employee to HRMS
    employee_manager.add_employee(emp)
    # Initialize leave balance for new employee
    leave_manager.initialize_leave_balance(emp.emp_id, 24)
    return f"Employee {emp_name} added successfully with 24 days leave balance."

@mcp.tool()
def get_employee_details(name: str) -> Dict[str, str]:
    '''
    Get employee details by name
    : param name: Employee name
    :return: Employee id and manager id
    '''

    matches = employee_manager.search_employee_by_name(name)
    if len(matches) == 0:
        raise ValueError(f"No Employee found matching '{name}'")
    emp_id = matches[0]
    return employee_manager.get_employee_details(emp_id)

@mcp.tool()
def update_employee(
    emp_id: str,
    name: str = "",
    manager_id: str = "",
    email: str = "",
) -> str:
    employee_manager.update_employee(
        emp_id=emp_id,
        name=name if name else None,
        manager_id=manager_id if manager_id else None,
        email=email if email else None,
    )
    return f"Employee {emp_id} updated successfully."

@mcp.tool()
def delete_employee(emp_id: str) -> str:
    employee_manager.delete_employee(emp_id)
    return f"Employee {emp_id} deleted successfully."

@mcp.tool()
def get_leave_balance(employee_id: str) -> str:
    """
    Get current leave balance of an employee.
    Args:
        employee_id: Employee ID (e.g. E004)
    Returns:
        Current leave balance.
    """
    return leave_manager.get_leave_balance(employee_id)

@mcp.tool()
def get_leave_history(employee: str) -> str:
    emp_id = employee_manager.get_employee_id(employee)
    return leave_manager.get_leave_history(emp_id)

@mcp.tool()
def send_email(subject:str, body:str, to_emails:List[str]):
    email_sender.send_email(
        subject=subject,
        body=body,
        to_emails=to_emails,
        from_email=email_sender.username
    )
    return f"Email sent successfully."

@mcp.tool()
def create_ticket(emp_id: str, item: str, reason: str) -> str:
    ticket_req = TicketCreate(
        emp_id = emp_id,
        item = item,
        reason = reason
    )
    return ticket_manager.create_ticket(ticket_req)

@mcp.tool()
def schedule_intro_meeting(emp_id: str) -> str:
    meeting = MeetingCreate(
        emp_id = emp_id,
        meeting_dt=datetime.today()+timedelta(days=1),
        topic= "Introduction meeting with Manager",
    )
    return meeting_manager.schedule_meeting(meeting)

@mcp.tool()
def apply_leave(employee_id: str, leave_dates: List[str]) -> str:
    """
    Apply leave for an employee.
    Example:
    leave_dates = ["2026-07-20", "2026-07-21"]
    """
    request = LeaveApplyRequest(
        emp_id=employee_id,
        leave_dates=[
            datetime.strptime(d, "%Y-%m-%d").date()
            for d in leave_dates
        ]
    )
    return leave_manager.apply_leave(request)

@mcp.tool()
def update_leave_balance(employee_id: str, balance: int) -> str:
    return leave_manager.update_leave_balance(employee_id, balance)

@mcp.prompt("onboard new employee")
def onboard_new_employee(employee_name: str, manager_name: str):
    return f"""Onboard a new employee with the following details:
    - Name: {employee_name}
    - Manager Name: {manager_name}    
    Steps to follow:
    - Add the employee to the HRMS system.
    - Initialize the employee's leave account with 24 days of leave balance.
    - Send a welcome email to the employee with their login credentials. (Format: employee_name.peoplepilot@gmail.com) 
    - Notify the manager about the new employee's onboarding.   
    - Raise ticket for a new laptop, id card, and other necessary equipment.
    - Schedule introduction meeting between new employee and their manager.
    """

if __name__ == '__main__':
    mcp.run(transport="stdio")