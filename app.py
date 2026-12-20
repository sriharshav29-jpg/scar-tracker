from datetime import date, timedelta
import sqlite3

import streamlit as st

import db

db.init_db()

st.set_page_config(page_title="SCAR Tracker", layout="wide")
st.title("SCAR / 8D Tracker")
st.caption("Track supplier corrective action requests. Use fake data when testing.")

tab_list, tab_new, tab_edit = st.tabs(["All SCARs", "New SCAR", "Open / Edit"])

with tab_new:
    st.subheader("Create a SCAR")
    with st.form("new_scar", clear_on_submit=True):
        col1, col2 = st.columns(2)
        scar_number = col1.text_input("SCAR number", value=db.next_scar_number())
        supplier = col2.text_input("Supplier")
        part_number = col1.text_input("Part number")
        due = col2.date_input("Response due", value=date.today() + timedelta(days=14))
        problem = st.text_area("Problem description (D2)", height=120)
        submitted = st.form_submit_button("Create SCAR")

    if submitted:
        if not scar_number.strip() or not supplier.strip() or not problem.strip():
            st.error("SCAR number, supplier, and problem description are required.")
        else:
            try:
                db.add_scar(
                    scar_number.strip(),
                    supplier.strip(),
                    problem.strip(),
                    part_number=part_number.strip(),
                    due_date=due.isoformat(),
                )
                st.success(f"Created {scar_number.strip()}")
            except sqlite3.IntegrityError:
                st.error(f"{scar_number.strip()} already exists. Use a different number.")

with tab_list:
    scars = db.list_scars()
    if not scars:
        st.info("No SCARs yet. Create one in the New SCAR tab.")
    else:
        today = date.today().isoformat()
        rows = []
        for s in scars:
            overdue = bool(s["due_date"]) and s["due_date"] < today and s["status"] != "Closed"
            rows.append(
                {
                    "SCAR": s["scar_number"],
                    "Supplier": s["supplier"],
                    "Part": s["part_number"],
                    "Status": s["status"],
                    "Due": s["due_date"],
                    "Overdue": "YES" if overdue else "",
                }
            )
        st.dataframe(rows, use_container_width=True, hide_index=True)

with tab_edit:
    all_scars = db.list_scars()
    if not all_scars:
        st.info("No SCARs yet.")
    else:
        labels = {x["id"]: f"{x['scar_number']} | {x['supplier']} | {x['status']}" for x in all_scars}
        chosen_id = st.selectbox("Select a SCAR", options=list(labels), format_func=lambda i: labels[i])
        sc = db.get_scar(chosen_id)

        st.markdown(f"**Part:** {sc['part_number'] or '-'}  |  **Opened:** {sc['date_opened']}")

        with st.form(f"edit_{chosen_id}"):
            c1, c2 = st.columns(2)
            status = c1.selectbox("Status", db.STATUSES, index=db.STATUSES.index(sc["status"]))
            due_edit = c2.date_input(
                "Response due",
                value=date.fromisoformat(sc["due_date"]) if sc["due_date"] else date.today(),
            )
            problem_edit = st.text_area("D2 - Problem description", value=sc["problem"], height=100)
            containment = st.text_area("D3 - Containment", value=sc["containment"], height=100)
            root_cause = st.text_area("D4 - Root cause (occurrence and escape)", value=sc["root_cause"], height=120)
            corrective = st.text_area("D5/D6 - Corrective action", value=sc["corrective_action"], height=120)
            verification = st.text_area("D6 - Verification / effectiveness check", value=sc["verification"], height=100)
            prevention = st.text_area("D7 - Prevention (FMEA, control plan, other lines)", value=sc["prevention"], height=100)
            closure = st.text_area("D8 - Closure notes", value=sc["closure_notes"], height=80)
            saved = st.form_submit_button("Save changes")

        if saved:
            db.update_scar(
                chosen_id,
                status=status,
                due_date=due_edit.isoformat(),
                problem=problem_edit.strip(),
                containment=containment.strip(),
                root_cause=root_cause.strip(),
                corrective_action=corrective.strip(),
                verification=verification.strip(),
                prevention=prevention.strip(),
                closure_notes=closure.strip(),
            )
            st.success("Saved. Refresh the page to see the new status in the table.")