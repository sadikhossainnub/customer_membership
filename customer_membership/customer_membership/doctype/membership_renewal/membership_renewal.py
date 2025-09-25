import frappe
from frappe.model.document import Document
from frappe.utils import add_months

class MembershipRenewal(Document):
	def validate(self):
		self.calculate_new_end_date()
	
	def calculate_new_end_date(self):
		if self.membership:
			membership = frappe.get_doc("Customer Membership", self.membership)
			membership_type = frappe.get_doc("Membership Type", membership.membership_type)
			self.new_end_date = add_months(membership.end_date, membership_type.validity_period or 12)
	
	def on_submit(self):
		self.renew_membership()
		self.status = "Completed"
	
	def renew_membership(self):
		membership = frappe.get_doc("Customer Membership", self.membership)
		membership.end_date = self.new_end_date
		membership.status = "Active"
		membership.save()
		
		frappe.msgprint(f"Membership {self.membership} renewed until {self.new_end_date}")