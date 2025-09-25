import frappe

def after_install():
	"""Setup default data after app installation"""
	create_default_membership_types()
	create_membership_fee_item()

def create_default_membership_types():
	"""Create default membership types"""
	membership_types = [
		{
			"membership_type_name": "Basic",
			"description": "Basic membership with standard benefits",
			"annual_fee": 1200,
			"monthly_fee": 100,
			"validity_period": 12,
			"benefits": [
				{"benefit_name": "Newsletter Access", "description": "Monthly newsletter"},
				{"benefit_name": "Basic Support", "description": "Email support"}
			]
		},
		{
			"membership_type_name": "Premium",
			"description": "Premium membership with enhanced benefits",
			"annual_fee": 3000,
			"monthly_fee": 250,
			"validity_period": 12,
			"benefits": [
				{"benefit_name": "Newsletter Access", "description": "Monthly newsletter"},
				{"benefit_name": "Priority Support", "description": "Phone and email support"},
				{"benefit_name": "Exclusive Events", "description": "Access to member-only events"}
			]
		}
	]
	
	for mt_data in membership_types:
		if not frappe.db.exists("Membership Type", mt_data["membership_type_name"]):
			mt = frappe.get_doc({
				"doctype": "Membership Type",
				**mt_data
			})
			mt.insert(ignore_permissions=True)

def create_membership_fee_item():
	"""Create Membership Fee item for invoicing"""
	if not frappe.db.exists("Item", "Membership Fee"):
		item = frappe.get_doc({
			"doctype": "Item",
			"item_code": "Membership Fee",
			"item_name": "Membership Fee",
			"item_group": "Services",
			"is_service_item": 1,
			"is_sales_item": 1,
			"is_purchase_item": 0,
			"is_stock_item": 0
		})
		item.insert(ignore_permissions=True)