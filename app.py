import streamlit as st
import os
from pdf_reader import (extract_form16_data)
from tax_engine import (calculate_old_regime,calculate_new_regime,suggest_itr)
st.title("💰 Indian Tax Automation")
st.subheader("Upload Tax Document")
salary_auto = 0
tds_auto = 0
d80c_auto = 0
d80d_auto = 0
uploaded_file = (st.file_uploader("Upload Form 16 (PDF)",type=["pdf"]))
if uploaded_file:

    os.makedirs(
        "documents",
        exist_ok=True
    )


    save_path = (
        f"documents/{uploaded_file.name}"
    )


    with open(
        save_path,
        "wb"
    ) as f:

        f.write(
            uploaded_file.read()
        )


    st.success(
        "Form 16 uploaded"
    )


    salary_auto, tds_auto = (
        extract_form16_data(
            save_path
        )
    )
    d80c_auto = 150000
    d80d_auto = 25000


    st.write(
        "DEBUG Salary:",
        salary_auto
    )


    st.write(
        "DEBUG TDS:",
        tds_auto
    )
salary = st.number_input("Annual Salary",value=
    int(
        salary_auto
    ))
d80c = st.number_input("80C",value=
    int(
        d80c_auto
    ))
d80d = st.number_input("80D",value=
    int(
        d80d_auto
    ))
tds = st.number_input("TDS Already Paid",value=
    int(
        tds_auto
    ))
if st.button("Calculate"):
    old = (
        calculate_old_regime(salary,d80c,d80d,tds))
    new = (calculate_new_regime(salary,tds))
    st.subheader("Old Regime")
    st.write(f"Taxable Income: ₹{old[0]:,.0f}")
    st.write(f"Tax: ₹{old[1]:,.0f}")
    st.write(f"{old[2]}: ₹{old[3]:,.0f}")
    st.divider()
    st.subheader("New Regime")
    st.write(f"Taxable Income: ₹{new[0]:,.0f}")
    st.write(f"Tax: ₹{new[1]:,.0f}")
    st.write(f"{new[2]}: ₹{new[3]:,.0f}")
    st.divider()
    if old[1] < new[1]:
        st.success("Recommended → Old Regime")
    else:
        st.success("Recommended → New Regime")
        itr = (suggest_itr(salary))
        st.divider()
        st.subheader("ITR Recommendation")
        st.success(f"Suggested Form: {itr}")