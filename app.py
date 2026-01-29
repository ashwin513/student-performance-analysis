
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Performance Analysis", layout="wide")
st.title("Student Performance Analysis")

data = {
    "Student": ["Amit","Sneha","Rohit","Pooja","Karan","Neha","Vikas"],
    "Marks": [78, 85, 62, 90, 70, 55, 88]
}

df = pd.DataFrame(data)

def performance_category(marks):
    if marks >= 75:
        return "Excellent"
    elif marks >= 60:
        return "Average"
    else:
        return "Needs Improvement"

df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
df["Performance"] = df["Marks"].apply(performance_category)

st.subheader("Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Average Marks", round(df["Marks"].mean(),2))
col2.metric("Highest Marks", df["Marks"].max())
col3.metric("Lowest Marks", df["Marks"].min())

st.subheader("Student Data")
st.dataframe(df)

st.subheader("Marks Distribution")
st.bar_chart(df.set_index("Student")["Marks"])

st.subheader("Insights")
st.write("- Majority of students have passed the examination.")
st.write("- Students with marks above 75 are categorized as Excellent.")
