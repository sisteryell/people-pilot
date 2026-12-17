
# 🚀 PeoplePilot - An HR Assist MCP Server

An AI-powered **HR Assistant** built using the **Model Context Protocol (MCP)** and **FastMCP**. PeoplePilot automates common HR operations such as employee management, leave management, IT ticket creation, meeting scheduling, and email notifications through natural language conversations.

## ✨ Features

- 👤 Add, update, and delete employees
- 🔍 Search employee details
- 📅 Apply leave and check leave balance
- 📜 View employee leave history
- 🎫 Create IT support tickets
- 🤝 Schedule introduction meetings
- 📧 Send email notifications
- 💬 Expose HR operations as MCP tools for AI assistants
- 🧪 Test and debug MCP tools using MCP Inspector

## 🛠️ Tech Stack

- Python 3.11
- FastMCP
- Model Context Protocol (MCP)
- Pydantic
- Python Dotenv
- Emails Library
- MCP Inspector

## 📁 Project Structure

```text
people-pilot/
│
├── HRMS/
│   ├── employee_manager.py
│   ├── leave_manager.py
│   ├── meeting_manager.py
│   ├── ticket_manager.py
│   ├── schemas.py
│   └── __init__.py
│
├── server.py
├── utils.py
├── emails.py
├── requirements.txt
├── README.md
├── pyproject.toml
├── .env.example
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd people-pilot
```

### 2. Create a virtual environment

**Windows:**

```powershell
python -m venv venv
```

**macOS/Linux:**

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 4. Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 5. Install dependencies

Using pip:

```bash
pip install -r requirements.txt
```

Alternatively, using uv:

```bash
uv sync
```

## 🔐 Environment Configuration

Create a `.env` file in the project root directory.

Add the required environment variables:

```env
CB_EMAIL=your_email@gmail.com
CB_EMAIL_PWD=your_app_password
```

**Note:**
- Configure email credentials if you want to test email notifications.
- Use a Gmail App Password instead of your regular Gmail password when applicable.
- Never commit your `.env` file or expose your credentials publicly.

## ▶️ Running the MCP Server

Make sure your virtual environment is activated.

Run:

```bash
python server.py
```

The MCP server starts using **STDIO transport** and can be connected to an MCP-compatible client.

## 🧪 Testing with MCP Inspector

MCP Inspector is an interactive developer tool that allows you to discover, inspect, and execute MCP tools through a browser interface.

It helps developers test and debug MCP servers without requiring Claude Desktop.

### 1. Prerequisites

Install:
- Python 3.11
- Node.js and npm

Download Node.js: https://nodejs.org/

Verify the installation:

```powershell
node --version
npm --version
```

### 2. Activate your virtual environment

Navigate to the project directory:

```powershell
cd people-pilot
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Launch MCP Inspector

Run the following command from the project root:

```powershell
npx -y @modelcontextprotocol/inspector .\venv\Scripts\python.exe server.py
```

This command:

- Launches MCP Inspector using npx.
- Starts the Python MCP server.
- Uses STDIO transport to communicate with the server.
- Provides a browser-based interface for testing MCP tools.

### 4. Connect to the MCP server

Once Inspector starts:

1. Open the browser URL printed in your terminal.
2. Select **STDIO** as the transport type.
3. Enter the following configuration if it is not populated automatically:

**Command:**

```text
.\venv\Scripts\python.exe
```

**Arguments:**

```text
server.py
```

4. Click **Connect**.
5. Navigate to the **Tools** tab.
6. Click **List Tools** to discover the available HR tools.

### 5. Execute and test MCP tools

Select any available tool, provide its required parameters, and click **Run Tool**.

Example test cases:

**Employee Management**
- Search for an employee by name.
- Add a new employee.
- Update employee information.
- Delete a test employee.

**Leave Management**
- Check leave balance for employee E004.
- Apply leave for an employee.
- View employee leave history.
- Update leave balance.

**IT Support**
- Create a laptop request.
- Create an IT support ticket.

**Meeting Management**
- Schedule an introduction meeting for a new employee.

**Email Notifications**
- Send a welcome email to a test employee.

### 6. Verify tool responses

MCP Inspector displays:

- Registered MCP tools.
- Tool descriptions and input schemas.
- Input parameters.
- Tool execution results.
- Errors and server responses.

**Note:** Start with read-only operations. Use dummy employee records and test email accounts for operations that modify data or send notifications.

Official MCP Inspector documentation:

https://github.com/modelcontextprotocol/inspector

## 🔧 Claude Desktop Configuration

PeoplePilot can also be integrated with Claude Desktop.

Add the following configuration to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "people-pilot": {
      "command": "C:\\path\\to\\people-pilot\\venv\\Scripts\\python.exe",
      "args": [
        "server.py"
      ],
      "cwd": "C:\\path\\to\\people-pilot"
    }
  }
}
```

Replace the paths with your actual project directory.

Restart Claude Desktop after saving the configuration.

## 💡 Example Prompts

Once connected to an MCP-compatible AI assistant, try these prompts:

- Add a new employee named John Doe.
- Show employee details for Md Azhar.
- Check leave balance for employee E004.
- Apply leave for E004 on 2026-07-20.
- Create a laptop request for employee E004.
- Schedule an introduction meeting for employee E004.
- Send a welcome email to a new employee.

## 👩‍💻 Author

**Md Azhar**

Built with ❤️ using **Python, FastMCP, and Model Context Protocol (MCP)**.
