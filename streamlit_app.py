import streamlit as st

st.set_page_config(page_title="Support Portal", page_icon="📋")

st.title("📋 Support Engagement Portal")

# Energy Toggle
support_need = st.select_slider(
    "Select Current Support Requirement:",
    options=["Low Interaction", "Standard", "High Collaborative"],
    value="Standard"
)

st.divider()

# Logic to define the "Master Menu" from Flyers
if support_need == "Low Interaction":
    st.warning("⚠️ PROXIMITY ALERT: External or Quiet Tasks Only.")
    tasks = [
        "Dog Walking (External)",
        "Garden Cutting & Clearance",
        "Garden Maintenance/Weeding",
        "Furniture & Household Rubbish Removal",
        "Food Package Collection",
        "Arrangement of House Adaptations (Ramps/Rails)",
        "Waste Management (Bins)",
        "Exterior Window/Sill Cleaning"
    ]
elif support_need == "Standard":
    st.info("ℹ️ ROUTINE: Background Maintenance.")
    tasks = [
        "Regular Property Cleaning",
        "Deep Clean (Bathroom/Kitchen)",
        "Laundry & Bedding Change",
        "Liaising with Professionals (Health/Social)",
        "Liaising with Family",
        "Hospital/Respite Transition Admin",
        "Pet Hygiene & Feeding (Cat/Dog)",
        "Vacuuming & General Tidy",
        "Surface Dusting & Sanitizing"
    ]
else:
    st.success("🤝 COLLABORATIVE: Direct Support & Organization.")
    tasks = [
        "Organising of Belongings",
        "Decluttering Project",
        "Specialist Clearance (Hoarding Support)",
        "Body Doubling / Parallel Working",
        "Support to Appointments",
        "Creative Space Reset",
        "Community Support Engagement",
        "Future Planning & Scheduling",
        "Meal Planning & Collaborative Prep"
    ]

st.subheader("Available Options for this Shift:")
for task in tasks:
    st.checkbox(task, key=task)

st.divider()
st.text_area("Shift Handover Notes:", placeholder="The PA will enter shift details here starting the 18th...")
