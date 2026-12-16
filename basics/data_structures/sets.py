development_tools = {"Python", "Git", "Docker", "Linux"}
monitoring_tools = {"Grafana", "Prometheus", "Linux", "Git"}

print("Common Tools:", development_tools & monitoring_tools)
print("All Tools:", development_tools | monitoring_tools)
print("Unique Development Tools:", development_tools - monitoring_tools)

development_tools.add("Jenkins")
development_tools.discard("Docker")

print("Updated Tools:", development_tools)
