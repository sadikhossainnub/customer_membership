app_name = "customer_membership"
app_title = "Customer Membership"
app_publisher = "primetchbd"
app_description = "Customer Membership"
app_email = "sayedtkg@gmail.com"
app_license = "mit"

# Scheduled Tasks
scheduler_events = {
	"daily": [
		"customer_membership.customer_membership.tasks.membership_tasks.check_expiring_memberships",
		"customer_membership.customer_membership.tasks.membership_tasks.expire_memberships"
	],
	"monthly": [
		"customer_membership.customer_membership.tasks.membership_tasks.process_auto_renewals"
	]
}

# Document Events
doc_events = {
	"Customer Membership": {
		"on_submit": "customer_membership.customer_membership.utils.send_welcome_email"
	}
}



# include js in doctype views
doctype_js = {
	"Membership Application": "public/js/membership_application.js",
	"Customer Membership": "public/js/customer_membership.js"
}

# Fixtures
fixtures = [
	{"dt": "Workflow", "filters": [["name", "in", ["Membership Application Workflow"]]]},
	{"dt": "Custom Field", "filters": [["dt", "=", "Customer"]]},
	"Item",
	"Membership Type"
]

# Installation
after_install = "customer_membership.customer_membership.install.after_install"