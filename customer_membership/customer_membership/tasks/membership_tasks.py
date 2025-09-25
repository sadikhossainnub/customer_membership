import frappe
from frappe.utils import add_days, today

def check_expiring_memberships():
	"""Check for memberships expiring in 7 days and send notifications"""
	expiry_date = add_days(today(), 7)
	
	memberships = frappe.get_all("Customer Membership", 
		filters={
			"status": "Active",
			"end_date": expiry_date
		},
		fields=["name", "customer", "end_date"]
	)
	
	for membership in memberships:
		send_expiry_notification(membership)

def expire_memberships():
	"""Expire memberships that have passed their end date"""
	expired_memberships = frappe.get_all("Customer Membership",
		filters={
			"status": "Active",
			"end_date": ["<", today()]
		}
	)
	
	for membership in expired_memberships:
		doc = frappe.get_doc("Customer Membership", membership.name)
		doc.status = "Expired"
		doc.save()

def process_auto_renewals():
	"""Process auto-renewals for memberships expiring in 30 days"""
	renewal_date = add_days(today(), 30)
	
	memberships = frappe.get_all("Customer Membership",
		filters={
			"status": "Active",
			"auto_renewal": 1,
			"end_date": renewal_date
		}
	)
	
	for membership in memberships:
		create_renewal(membership.name)

def send_expiry_notification(membership):
	"""Send expiry notification email"""
	customer = frappe.get_doc("Customer", membership.customer)
	
	if customer.email_id:
		frappe.sendmail(
			recipients=[customer.email_id],
			subject="Membership Expiring Soon",
			message=f"Your membership {membership.name} expires on {membership.end_date}. Please renew to continue enjoying benefits."
		)

def create_renewal(membership_name):
	"""Create renewal record for auto-renewal memberships"""
	membership = frappe.get_doc("Customer Membership", membership_name)
	
	renewal = frappe.get_doc({
		"doctype": "Membership Renewal",
		"membership": membership_name,
		"renewal_date": today(),
		"amount": membership.final_amount,
		"status": "Draft"
	})
	renewal.insert()
	renewal.submit()