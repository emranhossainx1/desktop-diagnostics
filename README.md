# Desktop Diagnostics 🛠️

A lightweight, automated system health-check and diagnostic utility tailored for IT Support Professionals and Helpdesk Technicians. This Python-based script allows administrators or end-users to audit Windows workstation health instantly from a standard non-admin terminal, generating a clean technical log for ticketing records.

## 🌟 Key Features
- **Storage Monitoring:** Automatically audits primary partition (`C:`) capacity and highlights low-space alerts.
- **Performance Profiling:** Tracks live CPU utilization and RAM allocation thresholds to identify system bottlenecks.
- **Network Layer Diagnostics:** Executes ICMP ping tests to verify external gateway routing and internet stability.
- **Windows Service Auditing:** Conducts read-only status checks on essential OS infrastructure components like the **Print Spooler (`Spooler`)** service.
- **Automated Log Asset:** Compiles all diagnostic data into a time-stamped, professional report (`it_health_report.txt`) and launches it instantly via Notepad.

---

## 🛠️ Prerequisites
Before running the script, ensure you have **Python 3.x** installed on your Windows machine. 

---

## 🚀 Installation & Usage

Follow these quick steps to set up and run the tool on your local machine:

```bash
# 1. Clone the Repository
git clone [https://github.com/emranhossainx1/desktop-diagnostics.git](https://github.com/emranhossainx1/desktop-diagnostics.git)
cd desktop-diagnostics

# 2. Install Required Dependencies
pip install psutil

# 3. Run the Tool
python win_it_diagnostic_free.py
