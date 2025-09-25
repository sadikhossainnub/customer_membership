import frappe
from frappe import _

@frappe.whitelist()
def get_membership_details(customer):
	"""Get current membership details for a customer"""
	membership = frappe.db.get_value("Customer Membership", 
		{"customer": customer, "status": "Active"},
		["name", "membership_type", "start_date", "end_date", "status", "payment_status"],
		as_dict=True
	)
	return membership

@frappe.whitelist()
def get_membership_benefits(membership_type):
	"""Get benefits for a membership type"""
	benefits = frappe.get_all("Membership Type Benefit",
		filters={"parent": membership_type},
		fields=["benefit_name", "description"]
	)
	return benefits

@frappe.whitelist()
def check_membership_eligibility(customer, membership_type):
	"""Check if customer is eligible for membership type"""
	existing = frappe.db.exists("Customer Membership", {
		"customer": customer,
		"membership_type": membership_type,
		"status": "Active"
	})
	
	if existing:
		return {"eligible": False, "message": "Customer already has active membership of this type"}
	
	# Check membership type capacity
	mt = frappe.get_doc("Membership Type", membership_type)
	if mt.max_members:
		current_count = frappe.db.count("Customer Membership", {
			"membership_type": membership_type,
			"status": "Active"
		})
		if current_count >= mt.max_members:
			return {"eligible": False, "message": "Membership type has reached maximum capacity"}
	
	return {"eligible": True, "message": "Eligible for membership"}

@frappe.whitelist()
def renew_membership(membership_name):
	"""Create renewal for existing membership"""
	membership = frappe.get_doc("Customer Membership", membership_name)
	
	renewal = frappe.get_doc({
		"doctype": "Membership Renewal",
		"membership": membership_name,
		"amount": membership.final_amount
	})
	renewal.insert()
	renewal.submit()
	
	return {"success": True, "renewal": renewal.name}