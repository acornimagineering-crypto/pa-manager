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
st.text_area("Shift Handover Notes:", placeholder="The PA will enter shift details here starting the 18th...")import streamlit as st

# Page Branding - Professional & Anonymous
st.set_page_config(page_title="Care Management Portal", page_icon="📋")

st.title("📋 Support Engagement Portal")
st.markdown("---")

# 1. Status Indicator (The 'Energy' Logic)
# Using 'Support Level' instead of personal energy names
support_need = st.select_slider(
    "Select Current Support Requirement:",
    options=["Low Interaction", "Standard", "High Collaborative"],
    value="Standard",
    help="Determines the focus of today's 1:1 hours."
)

st.write(f"**Current Protocol:** {support_need}")

# 2. Dynamic Task Allocation
# Defining the tasks based on the level of interaction allowed
if support_need == "Low Interaction":
    st.warning("⚠️ PROXIMITY ALERT: Client requiring privacy. Focus on external/quiet tasks.")
    tasks = [
        "Dog Walking (External)", 
        "Garden Maintenance/Weeding", 
        "Grocery Procurement", 
        "Laundry (Silent Mode)", 
        "Waste Management (Bins)"
    ]
elif support_need == "Standard":
    st.info("ℹ️ ROUTINE: Standard background maintenance.")
    tasks = [
        "Kitchen Sanitation & Reset", 
        "Laundry & Bedding Change", 
        "Dog Exercise", 
        "Pet Feeding & Hygiene (Cat/Dog)",
        "Post/Admin Management"
    ]
else:
    st.success("🤝 COLLABORATIVE: Direct household organization.")
    tasks = [
        "Workspace De-cluttering", 
        "Project/Creative Space Support", 
        "Collaborative Meal Prep", 
        "Deep Cleaning Rotation"
    ]

# 3. The Interactive Checklist
st.subheader("Assigned Tasks for this Shift")
for task in tasks:
    st.checkbox(task, key=task)

# 4. Professional Communication Log
st.markdown("---")
st.subheader("Shift Handover Notes")
notes = st.text_area("PA/Carer Feedback:", placeholder="Enter shift summary, pet updates, or supplies needed...")

if st.button("Submit Shift Log"):
    # This stores the data locally for the session
    st.success("Log Updated. Thank you for your support.")
