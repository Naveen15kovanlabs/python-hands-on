email = "  Arun.Kumar@Example.com  "

clean_email = email.strip()
normalized_email = clean_email.lower()

print("Cleaned:", clean_email)
print("Normalized:", normalized_email)
print("Starts With Arun:", normalized_email.startswith("arun"))
print("Ends With Domain:", normalized_email.endswith(".com"))
print("Contains @:", "@" in normalized_email)
print("Replace:", normalized_email.replace("example", "company"))

username = normalized_email.split("@")[0]
print("Username:", username)
