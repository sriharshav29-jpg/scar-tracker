from datetime import date, timedelta
import sqlite3

import streamlit as st

import db

db.init_db()

st.set_page_config(page_title="SCAR Tracker", layout="wide")
st.title("SCAR / 8D Tracker")
st.caption("Track supplier corrective action requests. Use fake data when testing.")

tab_list, tab_new = st.tabs(["All SCARs", "New SCAR"])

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