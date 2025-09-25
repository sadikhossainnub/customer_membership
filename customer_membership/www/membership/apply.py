import frappe

def get_context(context):
	context.membership_types = frappe.get_all("Membership Type", 
		filters={"is_active": 1},
		fields=["name", "membership_type_name", "description", "annual_fee", "monthly_fee"]
	)
	
	if frappe.form_dict.get("submit"):
		create_application()

def create_application():
	try:
		app = frappe.get_doc({
			"doctype": "Membership Application",
			"applicant_name": frappe.form_dict.get("applicant_name"),
			"email": frappe.form_dict.get("email"),
			"phone": frappe.form_dict.get("phone"),
			"membership_type": frappe.form_dict.get("membership_type"),
			"remarks": frappe.form_dict.get("remarks")
		})
		app.insert(ignore_permissions=True)
		frappe.msgprint("Application submitted successfully!")
	except Exception as e:
		frappe.msgprint(f"Error: {str(e)}")