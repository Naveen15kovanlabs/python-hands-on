age = 26
experience = 3
has_certification = True

eligible = age >= 21 and experience >= 2
certification_eligible = has_certification or experience >= 5

print("Experience Eligibility:", eligible)
print("Certification Eligibility:", certification_eligible)
print("Final Eligibility:", eligible and certification_eligible)
print("Not Eligible:", not eligible)
