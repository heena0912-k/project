import socket

# Function to scan ports
def port_scanner(target, ports):
    print(f"Scanning {target}...")
    for port in ports:
        try:
            # Create a socket
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)  # timeout for response
            result = s.connect_ex((target, port))  # try connecting
            if result == 0:
                print(f"Port {port} is OPEN")
            else:
                print(f"Port {port} is CLOSED")
            s.close()
        except Exception as e:
            print(f"Error scanning port {port}: {e}")

# Example usage
target_host = "scanme.nmap.org"   # Replace with IP or domain
ports_to_scan = [21, 22, 23, 25, 53, 80, 443]  # Common ports
port_scanner(target_host, ports_to_scan)
