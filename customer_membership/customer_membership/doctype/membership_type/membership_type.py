import frappe
from frappe.model.document import Document

class MembershipType(Document):
	def validate(self):
		if self.annual_fee and self.monthly_fee:
			if self.annual_fee < self.monthly_fee * 12:
				frappe.throw("Annual fee should be at least 12 times the monthly fee")