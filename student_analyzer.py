import pandas as pd
import streamlit as st
# python -m streamlit run student_analyzer.py
st.markdown(
    """
    <style>
    .stApp {
        background-color: #121212;
        color: white;
    }
    h1, h2, h3, h4, h5, h6, p, label {
        color: white !important;
    }
    .block-container {
        padding-top: 2rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Students Performance Portal")

file = st.file_uploader("Please upload the student file", type=['csv', 'xlsx'])

if file:
    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    df["marks_avg"] = df[["Math", "Science", "English"]].mean(axis=1)

    st.subheader("Top 3 Students")
    top3 = df.nlargest(3, "marks_avg")
    st.markdown(", ".join(top3["Name"].tolist()))

    st.subheader("Low Attendance Students (Below 75%)")
    low_att = df[df["Attendance"] < 75]["Name"].tolist()
    if low_att:
        st.markdown(", ".join(low_att))
    else:
        st.markdown("No students with low attendance.")

    df["Gender"] = df["Gender"].replace({"M": "Male", "F": "Female"})

    st.subheader("Average Marks by Gender")
    gender_avg = df.groupby("Gender")["marks_avg"].mean().round(2)
    st.dataframe(gender_avg.reset_index())

    st.subheader("Subject Averages")
    st.markdown(f"Math Average: {round(df['Math'].mean(), 2)}")
    st.markdown(f"Science Average: {round(df['Science'].mean(), 2)}")
    st.markdown(f"English Average: {round(df['English'].mean(), 2)}")

    st.subheader("Search Student Details")
    selected = st.selectbox("Select Student", df["Name"].tolist())
    if selected:
        st.dataframe(df[df["Name"] == selected].reset_index(drop=True))
