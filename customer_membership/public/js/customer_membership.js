frappe.ui.form.on('Customer Membership', {
	membership_type: function(frm) {
		if (frm.doc.membership_type) {
			frappe.db.get_doc('Membership Type', frm.doc.membership_type).then(doc => {
				frm.set_value('total_amount', doc.annual_fee || 0);
			});
		}
	},
	
	discount_percentage: function(frm) {
		calculate_final_amount(frm);
	},
	
	total_amount: function(frm) {
		calculate_final_amount(frm);
	}
});

function calculate_final_amount(frm) {
	let total = frm.doc.total_amount || 0;
	let discount = frm.doc.discount_percentage || 0;
	let final_amount = total - (total * discount / 100);
	frm.set_value('final_amount', final_amount);
}