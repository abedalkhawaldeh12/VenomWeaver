import platform
import os
import subprocess
import re

def check_registry_keys():
    """Checks for common VM-related registry keys on Windows."""
    if platform.system() != "Windows":
        return False

    # Check for VirtualBox Guest Additions DLL
    vbox_dll_path = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'System32\\VBoxHook.dll')
    if os.path.exists(vbox_dll_path):
        return True

    # This part would require a Windows-specific library or deeper registry interaction.
    # For now, we'll keep it simple and skip direct registry query via Python built-ins.

    return False

def check_mac_addresses():
    """Checks for common VM-related MAC address prefixes."""
    vm_mac_prefixes = [
        "00:05:69",  # VMware
        "00:0C:29",  # VMware
        "00:1C:14",  # VMware
        "00:50:56",  # VMware
        "08:00:27",  # VirtualBox
        "0A:00:27",  # VirtualBox
        "00:16:3E",  # Xen
        "00:03:FF",  # Microsoft Hyper-V
        "00:15:5D"   # Hyper-V
    ]
    
    try:
        if platform.system() == "Windows":
            output = subprocess.check_output("getmac /v", shell=True).decode()
            mac_addresses = re.findall(r"([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})", output)
        elif platform.system() == "Linux":
            output = subprocess.check_output("ifconfig", shell=True).decode()
            mac_addresses = re.findall(r"([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})", output)
        else:
            return False

        for mac_tuple in mac_addresses:
            mac = "".join(mac_tuple).upper().replace("-", ":")
            for prefix in vm_mac_prefixes:
                if mac.startswith(prefix):
                    return True
    except Exception:
        pass # Handle potential errors if getmac or ifconfig are not found

    return False

def check_running_processes():
    """Checks for common VM-related processes."""
    vm_process_names = [
        "vmtoolsd.exe",     # VMware Tools
        "vmwareuser.exe",   # VMware
        "vboxservice.exe",  # VirtualBox Guest Additions
        "vboxclient.exe",   # VirtualBox Guest Additions
        "VBoxTray.exe",     # VirtualBox Guest Additions
        "prl_tools.exe",    # Parallels Tools
        "prl_cc.exe"        # Parallels Tools
    ]

    try:
        if platform.system() == "Windows":
            output = subprocess.check_output("tasklist", shell=True).decode()
        elif platform.system() == "Linux":
            output = subprocess.check_output("ps aux", shell=True).decode()
        else:
            return False

        for process_name in vm_process_names:
            if process_name.lower() in output.lower():
                return True
    except Exception:
        pass # Handle potential errors if tasklist or ps are not found

    return False

def check_debugger_present():
    """Checks for common debugger processes (basic check)."""
    debugger_process_names = [
        "x64dbg.exe",
        "x32dbg.exe",
        "ollydbg.exe",
        "windbg.exe",
        "ImmunityDebugger.exe",
        "idaq64.exe", # IDA Pro 64-bit
        "idaq.exe"    # IDA Pro 32-bit
    ]

    try:
        if platform.system() == "Windows":
            output = subprocess.check_output("tasklist", shell=True).decode()
        elif platform.system() == "Linux":
            output = subprocess.check_output("ps aux", shell=True).decode()
        else:
            return False

        for process_name in debugger_process_names:
            if process_name.lower() in output.lower():
                return True
    except Exception:
        pass
    return False

def is_vm_environment():
    """Combines all checks to determine if running in a VM environment."""
    if check_registry_keys():
        return True
    if check_mac_addresses():
        return True
    if check_running_processes():
        return True
    return False

def is_analysis_environment():
    """Combines all checks to determine if running in an analysis environment (VM or debugger)."""
    if is_vm_environment():
        return True
    if check_debugger_present():
        return True
    return False

if __name__ == "__main__":
    if is_analysis_environment():
        print("[!] Analysis Environment Detected!")
    else:
        print("[*] No Analysis Environment Detected.")