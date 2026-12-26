import streamlit as st
import pandas as pd

st.title("Student Marks Analyser")
st.write("Upload a CSV with a Name column and one column per subject.")

file = st.file_uploader("Choose a CSV file", type="csv")

if file:
    data = pd.read_csv(file)
else:
    st.info("Showing sample data")
    data = pd.DataFrame({
        "Name": ["Asha", "Ravi", "Meena", "Kiran", "Neha"],
        "Maths": [78, 65, 92, 55, 81],
        "Java": [85, 70, 88, 62, 91],
        "Python": [90, 60, 95, 70, 84],
    })

subjects = data.select_dtypes("number").columns.tolist()

if "Name" not in data.columns or not subjects:
    st.error("The file needs a Name column and at least one marks column.")
    st.stop()

data["Average"] = data[subjects].mean(axis=1).round(2)
st.dataframe(data)

top = data.loc[data["Average"].idxmax()]
st.success(f"Topper: {top['Name']} ({top['Average']})")

for s in subjects:
    st.write(f"{s} topper: {data.loc[data[s].idxmax(), 'Name']}")

st.subheader("Average marks of students")
st.bar_chart(data.set_index("Name")["Average"])

st.subheader("Class average by subject")
st.bar_chart(data[subjects].mean())
