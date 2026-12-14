account_active = True
email_verified = True
subscription_expired = False

can_access_account = account_active and email_verified
renewal_required = subscription_expired or not account_active

print("Account Active:", account_active)
print("Email Verified:", email_verified)
print("Can Access:", can_access_account)
print("Renewal Required:", renewal_required)
print("Access Denied:", not can_access_account)
