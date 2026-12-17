# L1 Workstation Diagnostic Tool

A lightweight Python CLI tool built for **Level 1 Service Desk technicians** to automate first-line workstation triage and collect clean escalation logs for ITSM ticketing systems (e.g., ServiceNow, Jira).

## Problem Statement
In high-volume enterprise environments, Level 1 analysts frequently handle repetitive *"slow computer"* or *"no internet/VPN"* incidents. Manually checking system resources, IP connectivity, and DNS resolution wastes handle time and often leads to incomplete ticket notes when escalating to Level 2 engineering.

## Key Features
* **Cross-Platform Support:** Automatically detects Windows or macOS/Linux environments.
* **Resource Health Checks:** Uses `psutil` to inspect CPU load, RAM utilization, and main drive capacity (flagging disks over 90% capacity).
* **Network & DNS Triage:** Verifies external WAN reachability (`8.8.8.8`) and tests live DNS resolution.
* **Ticket-Ready Output:** Generates a formatted `.txt` diagnostic report ready to attach directly to an incident ticket.

## Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aaqilajjaward/l1-workstation-diagnostics.git
   cd l1-workstation-diagnostics
   ```

2. **Set up a virtual environment & install dependencies:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install psutil
   ```

3. **Run the diagnostic tool:**
   ```bash
   python diagnostic_tool.py
   ```
