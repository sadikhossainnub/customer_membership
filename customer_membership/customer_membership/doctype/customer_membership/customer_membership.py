import frappe
from frappe.model.document import Document
from frappe.utils import add_months, getdate, today

class CustomerMembership(Document):
	def validate(self):
		self.validate_duplicate_membership()
		self.calculate_amounts()
		self.set_end_date()
	
	def validate_duplicate_membership(self):
		existing = frappe.db.exists("Customer Membership", {
			"customer": self.customer,
			"status": "Active",
			"name": ["!=", self.name]
		})
		if existing:
			frappe.throw(f"Active membership already exists for customer {self.customer}")
	
	def calculate_amounts(self):
		if self.membership_type:
			membership_type = frappe.get_doc("Membership Type", self.membership_type)
			self.total_amount = membership_type.annual_fee or 0
			
			if self.discount_percentage:
				discount_amount = self.total_amount * (self.discount_percentage / 100)
				self.final_amount = self.total_amount - discount_amount
			else:
				self.final_amount = self.total_amount
	
	def set_end_date(self):
		if self.membership_type and self.start_date:
			membership_type = frappe.get_doc("Membership Type", self.membership_type)
			self.end_date = add_months(self.start_date, membership_type.validity_period or 12)
	
	def on_submit(self):
		self.create_sales_invoice()
	
	def create_sales_invoice(self):
		if self.final_amount > 0:
			invoice = frappe.get_doc({
				"doctype": "Sales Invoice",
				"customer": self.customer,
				"items": [{
					"item_code": "Membership Fee",
					"description": f"Membership Fee - {self.membership_type}",
					"qty": 1,
					"rate": self.final_amount
				}],
				"reference_doctype": "Customer Membership",
				"reference_name": self.name
			})
			invoice.insert()
			frappe.msgprint(f"Sales Invoice {invoice.name} created")