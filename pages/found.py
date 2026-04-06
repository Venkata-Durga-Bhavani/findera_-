import streamlit as st
import json
import re

st.title("🟢 Report Found Item")

# Person Details
person_name = st.text_input("Your Name")
contact = st.text_input("Contact Number")

# Item Details
item_name = st.text_input("Item Name")
desc = st.text_area("Description")
location = st.text_input("Found Location")

# Mobile validation function
def is_valid_mobile(num):
    return re.fullmatch(r"[6-9]\d{9}", num)

if st.button("Submit Found Item"):

    # Validation
    if not is_valid_mobile(contact):
        st.error("❌ Enter valid 10-digit Indian mobile number")

    elif not person_name or not roll_no or not item_name:
        st.warning("⚠ Please fill all required fields")

    else:
        with open("items.json", "r") as f:
            data = json.load(f)

        new_item = {
            "person_name": person_name,
            "roll_no": roll_no,
            "contact": contact,
            "item_name": item_name,
            "description": desc,
            "location": location
        }

        data["found_items"].append(new_item)

        with open("items.json", "w") as f:
            json.dump(data, f, indent=4)

        st.success("✅ Found item reported successfully!")