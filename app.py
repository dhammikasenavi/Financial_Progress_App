import streamlit as st
import pandas as pd
from io import BytesIO

# --- Configuration ---
st.set_page_config(page_title="Progress Report", layout="wide")

PROGRAMS = [
    "Preparation of Farming System Classification and classification maps",
    "Preparation of District Land Use Plans",
    "Preparation of Land Use Management Plans in Selected Sub River Basins",
    "Enhance the productivity of underutilized agricultural lands",
    "Preparation of village/micro watershed land use plans",
    "Preparation of land use management plans for water sources",
    "Conduct divisional land use planning committees"
]

DS_DIVISIONS = ["Kurunegala", "Polgahawela", "Kuliyapitiya East", "Wariyapola", "Nikaweratiya", "Maho", "Galgamuwa","Ambanpola","Giribawa","Ehetuwewa","Kotavehera","Ganewatte","Polpithigama","Ibbagamuwa","Maspotha","Rideegama",
"Mallawapitiya","Mawathagama","Weermbugedara","Narammala","Alawwa","Pannala","Kuliyapitiya West","Paduwasnuwara East",
"Paduwasnuwara West","Udubaddawa","Kobeigane","Rasnayakapura","Bamunakotuwa","Bingiriya"] # Add all here

st.title("💰 Financial Progress Reporting System")
st.subheader("District Land Use Planning Office - Kurunegala")

# --- Metadata Section ---
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        ds_division = st.selectbox("D.S. Division", DS_DIVISIONS)
        officer_name = st.text_input("Officer's Name")
    with col2:
        month = st.date_input("Report Month")
        designation = st.text_input("Designation")

st.markdown("---")

# --- Data Entry Section ---
st.write("### Financial Progress Input")
data = []

for i, program in enumerate(PROGRAMS, 1):
    with st.expander(f"{i}. {program}", expanded=True):
        c1, c2, c3 = st.columns(3)
        allocated = c1.number_input(f"Allocated Funds (Rs.)", min_value=0.0, key=f"alloc_{i}")
        prev_prog = c2.number_input(f"Progress up to Prev Month", min_value=0.0, key=f"prev_{i}")
        curr_prog = c3.number_input(f"Progress THIS Month", min_value=0.0, key=f"curr_{i}")
        
        total = prev_prog + curr_prog
        percentage = (total / allocated * 100) if allocated > 0 else 0
        
        st.caption(f"Total: Rs. {total:,.2f} | Progress: {percentage:.1f}%")
        
        data.append({
            "No": i,
            "Program": program,
            "Allocated": allocated,
            "Previous_Progress": prev_prog,
            "Current_Month_Progress": curr_prog,
            "Total_Progress": total,
            "Percentage": percentage
        })

# --- Submission Section ---
st.markdown("---")
if st.button("Generate Report (CSV)", type="primary"):
    if not officer_name:
        st.error("Please enter Officer's Name.")
    else:
        df = pd.DataFrame(data)
        # Add metadata to the dataframe
        df['DS_Division'] = ds_division
        df['Officer'] = officer_name
        df['Month'] = str(month)
        
        # Display Preview
        st.success("Report Generated Successfully!")
        st.dataframe(df)
        
        # Create CSV for download
        csv = df.to_csv(index=False).encode('utf-8')
        file_name = f"{ds_division}_{month}_Progress.csv"
        
        st.download_button(
            label="📥 Download CSV File",
            data=csv,
            file_name=file_name,
            mime="text/csv"
        )
        st.info("Please download this file and email it to the District Office.")