frappe.ui.form.on('Membership Application', {
	refresh: function(frm) {
		if (frm.doc.status === 'Pending') {
			frm.add_custom_button(__('Approve'), function() {
				frappe.call({
					method: 'approve_application',
					doc: frm.doc,
					callback: function(r) {
						frm.reload_doc();
					}
				});
			}, __('Actions'));
			
			frm.add_custom_button(__('Reject'), function() {
				frappe.call({
					method: 'reject_application',
					doc: frm.doc,
					callback: function(r) {
						frm.reload_doc();
					}
				});
			}, __('Actions'));
		}
	}
});