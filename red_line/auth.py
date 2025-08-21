import frappe

def azure_on_login(login_manager):
    user = login_manager.user

    if not user.endswith("@redcross.or.ke"):
        frappe.throw("Only Red Cross emails allowed.")

    # Auto-assign role
    if not frappe.db.exists("Has Role", {"parent": user, "role": "Red Cross Agent"}):
        doc = frappe.get_doc("User", user)
        doc.append("roles", {"role": "Red Cross Agent"})
        doc.save(ignore_permissions=True)
