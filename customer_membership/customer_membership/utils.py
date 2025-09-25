import frappe

def send_welcome_email(doc, method):
	"""Send welcome email when membership is submitted"""
	customer = frappe.get_doc("Customer", doc.customer)
	
	if customer.email_id:
		frappe.sendmail(
			recipients=[customer.email_id],
			subject="Welcome to Our Membership Program",
			message=f"""
			Dear {customer.customer_name},
			
			Welcome to our membership program! Your membership {doc.name} is now active.
			
			Membership Details:
			- Type: {doc.membership_type}
			- Start Date: {doc.start_date}
			- End Date: {doc.end_date}
			- Amount: {doc.final_amount}
			
			Thank you for joining us!
			"""
		)