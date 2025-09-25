### Customer Membership

A comprehensive Customer Membership module for ERPNext/Frappe with full workflow automation, payment tracking, and member management capabilities.

## Features

### Core DocTypes
- **Membership Type**: Define membership categories with pricing and benefits
- **Customer Membership**: Main membership records with automated calculations
- **Membership Application**: Handle new membership requests with approval workflow
- **Membership Payment**: Track membership fee payments
- **Membership Renewal**: Handle membership renewals

### Key Functionality
- Automated membership ID generation (MEM-YYYY-NNNNN format)
- End date calculation based on membership type validity
- Discount percentage calculations
- Duplicate membership validation
- Sales invoice generation on membership submission
- Email notifications for welcome, expiry reminders, and renewals

### Workflows
- **Membership Application**: Draft → Pending → Approved/Rejected
- Automated customer creation from applications
- Membership creation on application approval

### Automation & Scheduled Tasks
- **Daily**: Check expiring memberships (7-day notice)
- **Daily**: Auto-expire memberships past end date
- **Monthly**: Process auto-renewals for eligible memberships
- Email notifications for all membership events

### Reports
- **Membership Summary**: Overview by type and status with revenue tracking

### Web Interface
- Public membership application form at `/membership/apply`
- Customer portal integration

### API Endpoints
- `get_membership_details(customer)`: Get current membership info
- `get_membership_benefits(membership_type)`: Get membership benefits
- `check_membership_eligibility(customer, membership_type)`: Eligibility check
- `renew_membership(membership_name)`: Create renewal

### Installation

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch develop
bench install-app customer_membership
```

### Default Data
The app automatically creates:
- Basic and Premium membership types
- Membership Fee service item for invoicing
- Custom fields on Customer doctype

### Permissions
- **System Manager**: Full access to all features
- **Membership Manager**: Manage memberships and applications
- **Customer**: View own membership details

### Integration
- Seamless integration with ERPNext Customer, Sales Invoice, and Payment Entry
- Custom fields added to Customer doctype for membership tracking
- Automated invoice generation for membership fees

This module provides a complete membership management solution with minimal setup required.