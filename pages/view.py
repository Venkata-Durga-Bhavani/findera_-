import streamlit as st
import json

st.title("📋 Lost & Found Items")

# Load data
with open("items.json", "r") as f:
    data = json.load(f)

col1, col2 = st.columns(2)

# 🔴 Lost Items
with col1:
    st.subheader("🔴 Lost Items")

    for i, item in enumerate(data["lost_items"]):
        st.markdown(f"""
        **👤 {item['person_name']} ({item['roll_no']})**  
        📞 {item['contact']}  
        📦 **{item['item_name']}**  
        📝 {item['description']}  
        📍 {item['location']}
        """)

        # Delete button
        if st.button(f"✅ Mark as Returned {i}", key=f"lost_{i}"):
            data["lost_items"].pop(i)

            with open("items.json", "w") as f:
                json.dump(data, f, indent=4)

            st.success("Item removed (returned)")
            st.rerun()

        st.write("---")


# 🟢 Found Items
with col2:
    st.subheader("🟢 Found Items")

    for i, item in enumerate(data["found_items"]):
        st.markdown(f"""
        **👤 {item['person_name']} ({item['roll_no']})**  
        📞 {item['contact']}  
        📦 **{item['item_name']}**  
        📝 {item['description']}  
        📍 {item['location']}
        """)

        # Delete button
        if st.button(f"✅ Mark as Claimed {i}", key=f"found_{i}"):
            data["found_items"].pop(i)

            with open("items.json", "w") as f:
                json.dump(data, f, indent=4)

            st.success("Item removed (claimed)")
            st.rerun()

        st.write("---")