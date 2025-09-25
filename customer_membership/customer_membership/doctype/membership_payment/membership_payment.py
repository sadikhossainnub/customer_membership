import frappe
from frappe.model.document import Document

class MembershipPayment(Document):
	def on_submit(self):
		if self.status == "Paid":
			self.update_membership_payment_status()
	
	def update_membership_payment_status(self):
		membership = frappe.get_doc("Customer Membership", self.membership)
		membership.payment_status = "Paid"
		membership.save()
		frappe.msgprint(f"Payment status updated for membership {self.membership}")