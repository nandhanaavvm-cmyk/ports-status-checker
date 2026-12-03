# ports-status-checkerimport socket

def check_port(target_host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2)  # 2-second timeout
    try:
        result = sock.connect_ex((target_host, port))
        if result == 0:
            return "OPEN"
        else:
            return "CLOSED"
    except socket.gaierror:
        return "ERROR: Hostname could not be resolved."
    except socket.error:
        return "ERROR: Could not connect to server."
    finally:
        sock.close()

if __name__ == "__main__":
    print("--- Port Status Checker ---")
    host = input("Enter target IP or hostname (default: 127.0.0.1): ").strip() or "127.0.0.1"
    try:
        port_num = int(input("Enter port number to check (e.g., 80, 443, 22): "))
        if 1 <= port_num <= 65535:
            status = check_port(host, port_num)
            print(f"\nHost: {host} | Port: {port_num} -> Status: {status}")
        else:
            print("Invalid port number. Please enter a value between 1 and 65535.")
    except ValueError:
        print("Invalid input. Please enter a valid numeric port.")
