# Inbound Email Setup Guide WebTMA7

- **Source URL:** https://knowledgebase.tmasystems.net/hc/en-us/articles/45940305431821-Inbound-Email-Setup-Guide-WebTMA7
- **Source Type:** Official Vendor
- **Format:** Zendesk Help Center API
- **Retrieved:** 2026-12-23

---

### NOTE: AI features are available only to SaaS clients.

This guide provides step-by-step instructions for configuring inbound email settings, including screenshots and tips.

NOTE: This feature is part of the additional Integration Suite module. The Client Info / Inbound Emails Tab is only available if you have this module. In addition, AI features are available only to SaaS clients.

This document contains the following sections:

Step 1 - Access the Configuration

Step 2 - Configure Inbound Email Settings

Step 3 - Set Up Domain Whitelist

Step 4 - Configure Email Forwarding

## Step 1: Access the Configuration

- Go to Admin > Client Info .
- Click Edit on the Toolbar.
- Select the Inbound Emails Tab. Reminder: Integration Suite module required.
- Locate the Work Request row in the Inbound Email Type column.
- Click the Edit (pencil) icon to open the Edit Configuration flyout.

## Step 2: Configure Inbound Email Settings

In the Edit Configuration flyout, configure these options:

- Inbound Email Address : This address is unique for each client . Sending emails to this email address automatically creates a Work Request. If desired, this address can be used directly in a “mailto:” link, but for ease of use, WebTMA suggests asking your IT department to create a familiar email address such as BuildingMaintenance@myorg.com to forward it to the address you enter here.
- Active: Enable or disable the inbound email feature.
- Allow Linked Documents: Allow attachments from incoming emails to be linked to Work Requests.
- AI Suggestions: Get suggested tasks and location details based on email content from TMAi.
- Default Type (Required): Set the default Request Type for Work Requests created via Inbound Email.

## Step 3: Set Up Domain Whitelist (Optional)

By default, all email domains are accepted. After adding domains to the whitelist, only those listed will be allowed. This could be useful if you receive too many spam emails and/or want to restrict receipt to emails only from within your organization.

In Edit mode, follow these steps to add a domain:

- Expand the Work Request row to the second tier.
- Enter the email domain.
- (Optional) Add a Repair Center for requests from that domain.
- Click Save on the WebTMA toolbar.

## Step 4: Configure Email Forwarding

If you are using Exchange to manage your email, set up email forwarding to the Inbound Email Address described in Step 2.

This allows user-friendly email to be forwarded to the system-specific email address used by WebTMA. This also ensures incoming emails are automatically processed and converted into Work Requests.

### Establish Mail Contacts

From the Exchange Admin Center:

- Expand Recipients -> Contacts.
- Select Add a mail contact to open the New Mail Contact flyout.
On the New Mail Contact flyout, complete the following Basic Information :

- Display name
- Work Request Inbound email address
- Email alias
Click Next to continue.

On the Mail Contact Information Tab, enter optional information if desired.

Click Next to continue.

- Review the contact information.
- Click Create once validated.
This closes the flyout and returns you to the Exchange Admin Center.

### Configure the Forwarding Mailbox

This action establishes a forwarding mail box (e.g., myorg.com support email) to TMA System email.

From the Exchange Admin Center:

- Expand Recipients -> Mailboxes
- Click + Add a Shared Mailbox to see the Add a shared mailbox flyout.
Note: A user mailbox is acceptable; however, Shared Mailboxes do not require additional licensing and work very well in situations like this.

Supply the following:

- a display name
- the desired email address
- the domain
Optionally, you may supply an alias for the mailbox.

Click Create to have the new mailbox provisioned and close the flyout.

### Configure an Exchange Transport Rule

From the Exchange Admin Center :

- Expand Rules on the sidebar.
- Click + Add a rule
- Select Create a new rule .
- Name the new rule using the following format: newemail_inbound@yourdomain.com – Redirect.
- Click the Apply this rule if drop-down.
- Select The Recipient from the list of options.
- Select Is this person from the list of options in the adjacent drop-down.
- Click on Select one
- Locate the newly created shared mailbox.
- Select it.
- Click Save .
On the New transport rule flyout:

- Click the Do the following drop-down.
- Select Modify the message properties from the list of options.
- Select Set a message header from the list of options in the adjacent drop-down.
- Click Enter text.
- Supply the following in the text field: X-Forwarded-To.
- Click Save.
On the New transport rule flyout:

- Click Enter text .
Click Enter text .

- Supply the Work Request Inbound email address.
Supply the Work Request Inbound email address.

- Click Save .
- Click the + icon to add another section. On the New transport rule flyout.
Click the + icon to add another section.

On the New transport rule flyout.

- Expand the And drop-down.
- Select Redirect the message to from the list of options.
- Select These recipients from the list of options in the adjacent drop-down.
- Select the newly created Inbound Work Request email contact .
Select the newly created Inbound Work Request email contact .

- Click Save
On the New transport rule flyout.

- Review the new transport rule settings for accuracy.
- Click Next to continue.
Click Next to continue.

- Select Stop processing more rules check box.
- Click Next .
- Review the settings once more.
Review the settings once more.

- Click Finish .

### Enable Transport Rule

New Transport Rules are disabled by default . To enable your transport rule:

- Select the newly created transport rule from the list of rules.
- Toggle the switch from Disabled to Enabled.
- Review the full list of existing transport rules to ensure that no other rule is evaluated before the newly created rule in a way that would prevent it from being applied. See Note below.
NOTE : If a rule is processed first and is configured to “stop processing more rules,” then the new rule will not be triggered. If this condition is identified, the rules should be reordered so that the new rule is evaluated before any conflicting rules.