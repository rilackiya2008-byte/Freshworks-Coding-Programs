

issue = input("Enter issue type: ")
severity = int(input("Enter severity (1-5): "))

if severity >= 4:
    priority = "High"
elif severity >= 2:
    priority = "Medium"
else:
    priority = "Low"

print("\n--- Support Ticket ---")
print("Issue:", issue)
print("Severity:", severity)
print("Priority:", priority)
