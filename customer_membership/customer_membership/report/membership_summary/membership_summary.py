import frappe

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data

def get_columns():
	return [
		{"fieldname": "membership_type", "label": "Membership Type", "fieldtype": "Data", "width": 150},
		{"fieldname": "active", "label": "Active", "fieldtype": "Int", "width": 80},
		{"fieldname": "expired", "label": "Expired", "fieldtype": "Int", "width": 80},
		{"fieldname": "suspended", "label": "Suspended", "fieldtype": "Int", "width": 80},
		{"fieldname": "cancelled", "label": "Cancelled", "fieldtype": "Int", "width": 80},
		{"fieldname": "total", "label": "Total", "fieldtype": "Int", "width": 80},
		{"fieldname": "revenue", "label": "Revenue", "fieldtype": "Currency", "width": 120}
	]

def get_data(filters):
	membership_types = frappe.get_all("Membership Type", fields=["name"])
	data = []
	
	for mt in membership_types:
		row = {"membership_type": mt.name}
		
		# Count by status
		for status in ["Active", "Expired", "Suspended", "Cancelled"]:
			count = frappe.db.count("Customer Membership", {
				"membership_type": mt.name,
				"status": status
			})
			row[status.lower()] = count
		
		# Total count
		row["total"] = sum([row["active"], row["expired"], row["suspended"], row["cancelled"]])
		
		# Revenue calculation
		revenue = frappe.db.sql("""
			SELECT SUM(final_amount) 
			FROM `tabCustomer Membership` 
			WHERE membership_type = %s AND docstatus = 1
		""", mt.name)[0][0] or 0
		
		row["revenue"] = revenue
		data.append(row)
	
	return data