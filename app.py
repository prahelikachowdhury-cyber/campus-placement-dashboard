import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Campus Placement Analytics",
    page_icon="🎓",
    layout="wide"
)

# Custom Theme
st.markdown("""
<style>
.stApp {
    background-color: #F7F3EE;
    color: #30283A;
}

[data-testid="stSidebar"] {
    background-color: #35264A;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

h1, h2, h3 {
    color: #35264A !important;
}

p, label {
    color: #51465E;
}

[data-testid="stMetric"] {
    background-color: #E9DDF5;
    border: 1px solid #D5C3E8;
    padding: 20px;
    border-radius: 15px;
}

[data-testid="stMetricValue"] {
    color: #67458A !important;
}

[data-testid="stMetricLabel"] {
    color: #51465E !important;
}

.stDownloadButton button {
    background-color: #765493;
    color: white;
    border-radius: 10px;
    border: none;
}

[data-testid="stDataFrame"] {
    border: 1px solid #D5C3E8;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# Load Dataset
df = pd.read_csv("placements.csv")

# Header
st.title("🎓 Campus Placement Analytics")
st.caption("STUDENT PLACEMENT PERFORMANCE | ANALYTICS DASHBOARD")
st.divider()

# Sidebar
st.sidebar.title("⚙️ Dashboard Controls")
st.sidebar.write("Filter placement data")

departments = st.sidebar.multiselect(
    "Select Department",
    options=df["Department"].unique(),
    default=df["Department"].unique()
)

filtered_df = df[df["Department"].isin(departments)]

# Calculate Metrics
total_students = len(filtered_df)

placed_students = len(
    filtered_df[filtered_df["Status"] == "Placed"]
)

placement_rate = (
    placed_students / total_students * 100
    if total_students > 0 else 0
)

salary_data = filtered_df[
    filtered_df["Package_LPA"] > 0
]

average_package = (
    salary_data["Package_LPA"].mean()
    if not salary_data.empty else 0
)

highest_package = (
    salary_data["Package_LPA"].max()
    if not salary_data.empty else 0
)

# Metrics Section
st.subheader("Placement Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Students", total_students)
c2.metric("Students Placed", placed_students)
c3.metric("Placement Rate", f"{placement_rate:.1f}%")
c4.metric("Highest Package", f"{highest_package} LPA")

st.info(f"Average Package: {average_package:.2f} LPA")

st.divider()

# Department Analysis
st.subheader("📊 Department-wise Placement Analysis")

dept_data = filtered_df.groupby(
    ["Department", "Status"]
).size().reset_index(name="Students")

fig1 = px.bar(
    dept_data,
    x="Department",
    y="Students",
    color="Status",
    barmode="group",
    color_discrete_map={
        "Placed": "#9274B8",
        "Not Placed": "#D9A6A0"
    },
    template="plotly_white"
)

fig1.update_layout(
    paper_bgcolor="#F7F3EE",
    plot_bgcolor="#F7F3EE",
    font_color="#35264A"
)

st.plotly_chart(fig1, use_container_width=True)

# Company Analysis
st.subheader("🏢 Company-wise Hiring Analysis")

company_data = filtered_df[
    filtered_df["Status"] == "Placed"
]["Company"].value_counts().reset_index()

company_data.columns = ["Company", "Students"]

company_colors = {
    "TCS": "#6C5CE7",
    "Infosys": "#00B894",
    "Wipro": "#0984E3",
    "Accenture": "#E84393",
    "Deloitte": "#FDCB6E",
    "Amazon": "#E17055",
    "Cognizant": "#00CEC9",
    "Capgemini": "#A29BFE"
}

fig2 = px.pie(
    company_data,
    names="Company",
    values="Students",
    hole=0.55,
    color="Company",
    color_discrete_map=company_colors,
    template="plotly_white"
)

fig2.update_traces(
    textposition="inside",
    textinfo="percent+label",
    marker=dict(line=dict(color="#F7F3EE", width=3))
)

fig2.update_layout(
    paper_bgcolor="#F7F3EE",
    font_color="#35264A",
    legend_title="Companies"
)

st.plotly_chart(fig2, use_container_width=True)

# Salary Analysis
st.subheader("💰 Salary Package Distribution")

fig3 = px.histogram(
    salary_data,
    x="Package_LPA",
    nbins=10,
    template="plotly_white",
    color_discrete_sequence=["#9274B8"]
)

fig3.update_layout(
    paper_bgcolor="#F7F3EE",
    plot_bgcolor="#F7F3EE",
    font_color="#35264A",
    xaxis_title="Package (LPA)",
    yaxis_title="Number of Students"
)

st.plotly_chart(fig3, use_container_width=True)

# Student Records
st.divider()

st.subheader("📋 Student Placement Records")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# Download Report
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Placement Report",
    data=csv,
    file_name="placement_report.csv",
    mime="text/csv"
)

st.success("Placement Analytics Dashboard Loaded Successfully!")