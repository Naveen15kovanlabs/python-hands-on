server_details = ("web-server-01", "192.168.1.10", 8080, "Active")

server_name, ip_address, port, status = server_details

print("Server:", server_name)
print("IP Address:", ip_address)
print("Port:", port)
print("Status:", status)
print("Total Details:", len(server_details))
print("Port Exists:", 8080 in server_details)
