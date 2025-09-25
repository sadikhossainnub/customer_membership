import frappe
from frappe.model.document import Document

class MembershipApplication(Document):
	def on_submit(self):
		self.status = "Pending"
	
	def approve_application(self):
		customer = self.get_or_create_customer()
		membership = frappe.get_doc({
			"doctype": "Customer Membership",
			"customer": customer.name,
			"membership_type": self.membership_type,
			"status": "Active",
			"payment_status": "Pending"
		})
		membership.insert()
		membership.submit()
		
		self.status = "Approved"
		self.save()
		
		frappe.msgprint(f"Membership {membership.name} created for customer {customer.name}")
		return membership
	
	def reject_application(self):
		self.status = "Rejected"
		self.save()
		frappe.msgprint("Application rejected")
	
	def get_or_create_customer(self):
		existing_customer = frappe.db.get_value("Customer", {"email_id": self.email})
		
		if existing_customer:
			return frappe.get_doc("Customer", existing_customer)
		
		customer = frappe.get_doc({
			"doctype": "Customer",
			"customer_name": self.applicant_name,
			"email_id": self.email,
			"mobile_no": self.phone,
			"customer_group": "Individual",
			"territory": "All Territories"
		})
		customer.insert()
		return customer