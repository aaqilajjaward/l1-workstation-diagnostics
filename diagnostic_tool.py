import platform
import socket
import subprocess
from datetime import datetime
import psutil


def check_network(host="8.8.8.8"):
    """Pings an external IP to verify basic internet/WAN connectivity."""
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "1", host]
    try:
        subprocess.check_output(command, stderr=subprocess.STDOUT)
        return "ONLINE (Reachable)"
    except subprocess.CalledProcessError:
        return "OFFLINE (Unreachable - Check NIC/VPN)"


def check_dns(domain="qantas.com"):
    """Tests if DNS resolution is working properly."""
    try:
        ip = socket.gethostbyname(domain)
        return f"OK ({domain} -> {ip})"
    except socket.gaierror:
        return f"FAILED (Cannot resolve {domain})"


def get_system_diagnostics():
    """Gathers core hardware, OS, and network health metrics for L1 triage."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    hostname = socket.gethostname()
    os_info = f"{platform.system()} {platform.release()}"

    # CPU & Memory
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    ram_used_gb = round(memory.used / (1024**3), 2)
    ram_total_gb = round(memory.total / (1024**3), 2)

    # Disk Space (Root/Main Drive)
    disk_path = "C:\\" if platform.system().lower() == "windows" else "/"
    disk = psutil.disk_usage(disk_path)
    disk_free_gb = round(disk.free / (1024**3), 2)
    disk_status = "WARNING: Low Disk Space!" if disk.percent > 90 else "OK"

    # Network Checks
    wan_status = check_network("8.8.8.8")
    dns_status = check_dns("qantas.com")

    report = f"""====================================================
L1 SERVICE DESK - WORKSTATION DIAGNOSTIC REPORT
====================================================
Timestamp       : {now}
Hostname        : {hostname}
OS Version      : {os_info}

[RESOURCE UTILIZATION]
CPU Usage       : {cpu_usage}%
Memory (RAM)    : {ram_used_gb} GB / {ram_total_gb} GB ({memory.percent}%)
Main Disk ({disk_path})   : {disk.percent}% used ({disk_free_gb} GB free) -> {disk_status}

[NETWORK & CONNECTIVITY]
External Ping   : {wan_status}
DNS Resolution  : {dns_status}

[L1 TRIAGE NOTES]
- Attach this log to ServiceNow/Jira before escalating to L2.
====================================================
"""
    return report


if __name__ == "__main__":
    print("Running L1 Workstation Diagnostics...\n")
    diagnostic_report = get_system_diagnostics()
    print(diagnostic_report)

    filename = "sample_diagnostic_report.txt"
    with open(filename, "w") as file:
        file.write(diagnostic_report)
    print(f"Report saved to {filename}")
