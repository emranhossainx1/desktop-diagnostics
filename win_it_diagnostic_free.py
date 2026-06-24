import os
import shutil
import subprocess
import platform
import time
import psutil

def clear_screen():
    """Clears the Command Prompt screen for a clean UI."""
    os.system('cls' if os.name == 'nt' else 'clear')

def generate_banner():
    """Generates a professional corporate IT Helpdesk CLI banner."""
    print("=" * 70)
    print("                ENTERPRISE IT SUPPORT & DIAGNOSTIC TOOL               ")
    print("=" * 70)
    print(f"Target OS   : {platform.system()} {platform.release()} (Arch: {platform.machine()})")
    print(f"Hostname    : {platform.node()}")
    print(f"Timestamp   : {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70 + "\n")

def check_disk_space():
    """Analyzes primary storage (C:) health and checks availability."""
    print("[*] Auditing System Disk Space (C:)...")
    total, used, free = shutil.disk_usage("C:")
    
    total_gb = total / (2**30)
    free_gb = free / (2**30)
    used_percent = (used / total) * 100
    
    print(f"    -> Total Capacity : {total_gb:.2f} GB")
    print(f"    -> Available Space: {free_gb:.2f} GB")
    print(f"    -> Storage Used   : {used_percent:.1f}%")
    
    if free_gb < 10.0:
        status = "⚠️ WARNING: Low Disk Space! Recommended to run cleanmgr."
    else:
        status = "✅ SUCCESS: Primary partition storage level is optimal."
        
    print(f"    Status: {status}\n")
    return f"Disk Space Status: {free_gb:.2f} GB Free ({used_percent:.1f}% Used) -> {status}"

def check_cpu_and_ram():
    """Monitors live CPU utilizing trends and physical memory (RAM) allocation."""
    print("[*] Evaluating CPU & RAM Utilization...")
    
    cpu_usage = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    
    print(f"    -> CPU Utilization: {cpu_usage}%")
    print(f"    -> Total RAM      : {ram.total / (2**30):.2f} GB")
    print(f"    -> Memory In Use  : {ram.percent}%")
    
    if ram.percent > 85.0 or cpu_usage > 90.0:
        status = "⚠️ WARNING: High Resource Exhaustion Detected!"
    else:
        status = "✅ SUCCESS: System performance resources are stable."
        
    print(f"    Status: {status}\n")
    return f"Performance Status: CPU: {cpu_usage}%, RAM: {ram.percent}% -> {status}"

def check_network():
    """Tests network connectivity via ICMP Ping without modifying network stack."""
    print("[*] Testing Enterprise Network Connectivity...")
    gateway_target = "8.8.8.8" # Google Public DNS
    
    # Executing normal ping command
    ping_command = ["ping", "-n", "1", gateway_target]
    response = subprocess.run(ping_command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    if response.returncode == 0:
        status = "✅ SUCCESS: External gateway routing is operational."
        print(f"    Status: {status}\n")
        return f"Network Layer: Operational -> {status}"
    else:
        status = "❌ ERROR: Internet Destination Unreachable! Check LAN cable or Router."
        print(f"    Status: {status}\n")
        return f"Network Layer: Critical Failure -> {status}"

def check_windows_services():
    """Checks essential Windows service state (Read-Only mode, no admin required)."""
    print("[*] Auditing Critical Windows Services...")
    service_name = "Spooler" # Print Spooler Service
    
    try:
        service_info = psutil.win_service_get(service_name)
        service_status = service_info.status()
        print(f"    -> Service [{service_name}] Status: '{service_status.upper()}'")
        
        if service_status != 'running':
            status = f"⚠️ WARNING: Windows '{service_name}' service is currently offline."
        else:
            status = f"✅ SUCCESS: Managed Windows services are fully running."
            
    except Exception as e:
        status = f"⚠️ NOTICE: Could not query service state ({str(e)})."
        
    print(f"    Status: {status}\n")
    return f"Service Infrastructure: -> {status}"

def save_and_open_report(disk, perf, net, svc):
    """Generates an IT log asset file and automatically opens it via Notepad."""
    report_file = "it_health_report.txt"
    
    with open(report_file, "w", encoding="utf-8") as file:
        file.write("=" * 75 + "\n")
        file.write("                    OFFICIAL IT HELPDESK HEALTH REPORT                    \n")
        file.write("=" * 75 + "\n")
        file.write(f"Report Generated On : {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Endpoint Hostname   : {platform.node()}\n")
        file.write(f"Architecture/OS     : {platform.system()} {platform.release()}\n")
        file.write("-" * 75 + "\n")
        file.write(f"[STORAGE]     {disk}\n")
        file.write(f"[RESOURCES]   {perf}\n")
        file.write(f"[NETWORK]     {net}\n")
        file.write(f"[SERVICES]    {svc}\n")
        file.write("=" * 75 + "\n")
        file.write("Status: Diagnostic Completed Successfully.\n")
        
    print(f"[+] Diagnostic complete! Log recorded at: '{os.path.abspath(report_file)}'")
    print("[+] Launching report window...")
    time.sleep(1)
    os.system(f"notepad {report_file}")

if __name__ == "__main__":
    clear_screen()
    generate_banner()
    
    # Run the audit pipeline without needing admin bypass
    disk_log = check_disk_space()
    perf_log = check_cpu_and_ram()
    net_log = check_network()
    svc_log = check_windows_services()
    
    print("=" * 70)
    save_and_open_report(disk_log, perf_log, net_log, svc_log)
    print("=" * 70)
