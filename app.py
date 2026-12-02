import streamlit as st
import base64
from pathlib import Path

from regression import predict_population
from auth import create_database, signup_user, login_user


# Page configuration
st.set_page_config(
    page_title="Wildlife Explorer",
    page_icon="🐾",
    layout="wide"
)


# Create database
create_database()


# Login session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# Load wildlife image
image_path = Path("images/wildlife_home.jpeg")

if image_path.exists():

    image_data = base64.b64encode(
        image_path.read_bytes()
    ).decode()

    image_background = f"data:image/jpeg;base64,{image_data}"

else:

    image_background = ""


# Custom Theme
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #151719;
    color: #F4F0E8;
}

/* Main spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

/* Headings */
h1, h2, h3 {
    color: #F4F0E8 !important;
}

/* Paragraphs */
p {
    color: #B8B5AC;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #1C2023;
}

/* Sidebar text */
[data-testid="stSidebar"] p {
    color: #D8D3C9;
}

/* Statistics cards */
[data-testid="stMetric"] {
    background-color: #252A2D;
    border: 1px solid #45413A;
    padding: 20px;
    border-radius: 14px;
}

/* Statistics values */
[data-testid="stMetricValue"] {
    color: #D9AA55;
}

/* Buttons */
.stButton > button {
    background-color: #D9AA55;
    color: #151719;
    border-radius: 9px;
    border: none;
    font-weight: bold;
    padding: 10px 22px;
}

/* Hero banner */
.hero {
    height: 320px;
    border-radius: 18px;
    overflow: hidden;
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 25px;
    margin-bottom: 30px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 43px;
    font-weight: bold;
}

.hero h3 {
    color: #E6B85C !important;
    font-size: 23px;
}

.hero p {
    color: #FFFFFF;
    font-size: 16px;
}

/* Information cards */
.info-card {
    background-color: #252A2D;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #45413A;
    min-height: 190px;
}

.info-card h3 {
    color: #D9AA55 !important;
}

.info-card p {
    color: #D0CEC7;
    line-height: 1.7;
}

/* Conservation message */
.conservation-card {
    background-color: #252A2D;
    border: 1px solid #D9AA55;
    border-radius: 15px;
    padding: 25px;
    text-align: center;
}

.conservation-card h3 {
    color: #D9AA55 !important;
}

/* Header */
header[data-testid="stHeader"] {
    background-color: transparent;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("🐾 Wildlife Explorer")

st.sidebar.write("Protecting Wildlife Through Data")

st.sidebar.markdown("---")


# Navigation options
# Navigation options
if st.session_state.logged_in:

  navigation_options = [
    "Home",
    "Dashboard",
    "Animal Records",
    "Population Analysis",
    "Extinction Countdown",
    "Conservation Status",
    "Wildlife Prediction",
    "About Project"
]

else:

    navigation_options = [
        "Home",
        "Login"
    ]


page = st.sidebar.radio(
    "NAVIGATION",
    navigation_options
)

# Logout button
if st.session_state.logged_in:

    st.sidebar.markdown("---")

    st.sidebar.write(
        "Welcome, " + st.session_state.username
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False

        st.session_state.username = ""

        st.rerun()


st.sidebar.markdown("---")

st.sidebar.caption("Wildlife Conservation & Monitoring")


# HOMEPAGE
if page == "Home":

    # Hero banner
    if image_background:

        st.markdown(f"""
<div class="hero" style="
background-image:
linear-gradient(rgba(0,0,0,0.30), rgba(0,0,0,0.65)),
url('{image_background}');
">

<h1>🐘 WILDLIFE EXPLORER</h1>

<h3>Discover. Monitor. Protect.</h3>

<p>
Explore wildlife populations and help protect
endangered species around the world.
</p>

<p style="color:#E6B85C;">
Every Species Matters. Every Life Counts.
</p>

</div>
""", unsafe_allow_html=True)

    else:

        st.error("Wildlife image not found. Check your images folder.")


    # Wildlife overview
    st.subheader("🌍 Wildlife Overview")

    st.write(
        "Explore wildlife populations and understand "
        "the importance of animal conservation."
    )


    # Statistics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("🐾 Total Species", "120")
    col2.metric("⚠️ Endangered", "35")
    col3.metric("🌱 Stable Species", "48")
    col4.metric("📉 Declining", "37")


    st.markdown("---")


    # Information cards
    left, right = st.columns(2)

    with left:

        st.markdown("""
<div class="info-card">
<h3>🦁 Population Monitoring</h3>
<p>
Monitor animal populations and explore whether
species numbers are increasing, decreasing,
or remaining stable.
</p>
<p style="color:#D9AA55;">
Understanding Population Trends
</p>
</div>
""", unsafe_allow_html=True)


    with right:

        st.markdown("""
<div class="info-card">
<h3>⏳ Extinction Countdown</h3>
<p>
Explore estimated population decline and
projected extinction-risk timelines
for wildlife species.
</p>
<p style="color:#D9AA55;">
Every Year of Conservation Matters
</p>
</div>
""", unsafe_allow_html=True)


    st.markdown("---")


    # Conservation message
    st.markdown("""
<div class="conservation-card">
<h3>🌍 Protect Wildlife, Protect Our Future</h3>
<p>
Understanding wildlife data helps us recognize
threats, monitor species, and support conservation.
</p>
</div>
""", unsafe_allow_html=True)


# LOGIN PAGE
elif page == "Login":

    st.title("🐾 Welcome to Wildlife Explorer")

    st.write(
        "Login or create an account to explore wildlife data."
    )

    login_tab, signup_tab = st.tabs(
        ["Login", "Sign Up"]
    )


    # LOGIN FORM
    with login_tab:

        st.subheader("Welcome Back")

        username = st.text_input(
            "Username",
            key="login_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login"):

            if username and password:

                success, message = login_user(
                    username,
                    password
                )

                if success:

                    st.session_state.logged_in = True

                    st.session_state.username = username

                    st.success(message)

                    st.rerun()

                else:

                    st.error(message)

            else:

                st.warning(
                    "Please enter your username and password."
                )


    # SIGNUP FORM
    with signup_tab:

        st.subheader("Create Your Account")

        new_username = st.text_input(
            "Choose Username",
            key="signup_username"
        )

        new_email = st.text_input(
            "Email Address",
            key="signup_email"
        )

        new_password = st.text_input(
            "Create Password",
            type="password",
            key="signup_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )


        if st.button("Create Account"):

            if not new_username or not new_email or not new_password or not confirm_password:

                st.warning("Please fill in all fields.")

            elif "@" not in new_email or "." not in new_email:

                st.error("Please enter a valid email address.")

            elif new_password != confirm_password:

                st.error("Passwords do not match.")

            elif len(new_password) < 6:

                st.error("Password must contain at least 6 characters.")

            else:

                success, message = signup_user(
                    new_username,
                    new_email,
                    new_password
                )

                if success:

                    st.success(message)

                else:

                    st.error(message)


# OTHER DASHBOARD PAGES
else:

    if not st.session_state.logged_in:

        st.warning("Please login to access this section.")

    else:

        import pandas as pd

        # Load wildlife dataset
        wildlife_data = pd.read_csv(
            "data/wildlife_data.csv"
        )


          # DASHBOARD OVERVIEW
        if page == "Dashboard":

            st.title("🐾 Wildlife Dashboard")

            st.write(
                "Monitor wildlife populations and explore "
                "important conservation information."
            )

            st.markdown("---")

            # Calculate statistics
            total_species = wildlife_data["Species"].nunique()

            total_records = len(wildlife_data)

            total_endangered = wildlife_data[
                wildlife_data["Conservation_Status"] == "Endangered"
            ]["Species"].nunique()

            total_vulnerable = wildlife_data[
                wildlife_data["Conservation_Status"] == "Vulnerable"
            ]["Species"].nunique()

            # Display statistics
            col1, col2, col3, col4 = st.columns(4)

            col1.metric("🐾 Total Species", total_species)
            col2.metric("📋 Total Records", total_records)
            col3.metric("⚠️ Endangered", total_endangered)
            col4.metric("🌿 Vulnerable", total_vulnerable)

            st.markdown("---")

            st.subheader("🌍 Wildlife Conservation Overview")

            st.write(
                "Wildlife population monitoring helps us "
                "understand changes in animal populations "
                "and identify species that need conservation."
            )

            st.info(
                "Explore the dashboard sections to discover "
                "animal records, population trends, and "
                "estimated extinction risks."
            )


        # ANIMAL RECORDS
        elif page == "Animal Records":

            st.title("🐅 Animal Records")

            st.write(
                "Search for an animal to explore its "
                "population information and conservation status."
            )

            st.markdown("---")

            st.subheader("🔎 Search Wildlife Species")

            animal_list = sorted(
                wildlife_data["Species"].unique()
            )

            selected_animal = st.selectbox(
                "Search or select an animal:",
                animal_list
            )

            animal_data = wildlife_data[
                wildlife_data["Species"] == selected_animal
            ]

            st.markdown("---")

            st.subheader("🐾 Animal Information")

            latest_record = animal_data.iloc[-1]

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Latest Population",
                f"{latest_record['Population']:,}"
            )

            col2.metric(
                "Conservation Status",
                latest_record["Conservation_Status"]
            )

            col3.metric(
                "Latest Recorded Year",
                int(latest_record["Year"])
            )

            st.markdown("---")

            st.subheader("🌍 Habitat & Location")

            col1, col2 = st.columns(2)

            col1.info(
                "Habitat: " + latest_record["Habitat"]
            )

            col2.info(
                "Region: " + latest_record["Region"]
            )

            st.markdown("---")

            st.subheader("📋 Historical Population Records")

            st.write(
                "The following records show the population "
                "of this animal over different years."
            )

            st.dataframe(
                animal_data,
                use_container_width=True,
                hide_index=True
            )


        # POPULATION ANALYSIS
        elif page == "Population Analysis":

            import plotly.express as px

            st.title("📊 Population Analysis")

            st.write(
                "Explore wildlife population changes "
                "and understand population trends over time."
            )

            st.markdown("---")

            st.subheader("🔎 Select Animal Species")

            animal_list = sorted(
                wildlife_data["Species"].unique()
            )

            selected_animal = st.selectbox(
                "Choose an animal:",
                animal_list,
                key="population_animal"
            )

            animal_data = wildlife_data[
                wildlife_data["Species"] == selected_animal
            ]

            st.markdown("---")

            st.subheader(
                "📈 Population Trend of " + selected_animal
            )

            fig = px.line(
                animal_data,
                x="Year",
                y="Population",
                markers=True,
                title="Population Changes Over the Years"
            )

            fig.update_layout(
                plot_bgcolor="#252A2D",
                paper_bgcolor="#151719",
                font_color="#F4F0E8",
                xaxis_title="Year",
                yaxis_title="Population"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # Population summary
            first_population = int(
                animal_data.iloc[0]["Population"]
            )

            latest_population = int(
                animal_data.iloc[-1]["Population"]
            )

            population_change = (
                latest_population - first_population
            )

            st.markdown("---")

            st.subheader("📋 Population Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "2018 Population",
                f"{first_population:,}"
            )

            col2.metric(
                "2024 Population",
                f"{latest_population:,}"
            )

            col3.metric(
                "Population Change",
                f"{population_change:+,}"
            )
               # Population Aggregation
            st.markdown("---")

            st.subheader("📊 Population Aggregation")

            average_population = int(
                animal_data["Population"].mean()
            )

            highest_population = int(
                animal_data["Population"].max()
            )

            lowest_population = int(
                animal_data["Population"].min()
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Average Population",
                f"{average_population:,}"
            )

            col2.metric(
                "Highest Recorded Population",
                f"{highest_population:,}"
            )

            col3.metric(
                "Lowest Recorded Population",
                f"{lowest_population:,}"
            )

            st.markdown("---")

            st.subheader("📋 Population Statistics by Species")

            aggregated_data = wildlife_data.groupby(
                "Species"
            )["Population"].agg(
                Average="mean",
                Highest="max",
                Lowest="min"
            ).round(0)

            st.dataframe(
                aggregated_data,
                use_container_width=True
            )
          
         # EXTINCTION COUNTDOWN
        elif page == "Extinction Countdown":

            import plotly.express as px

            st.title("⏳ Extinction Countdown")

            st.write(
                "Explore population trends and estimated extinction "
                "timelines for different wildlife species."
            )

            st.markdown("---")

            selected_species = st.selectbox(
                "Select a Species",
                wildlife_data["Species"].unique()
            )

            species_data = wildlife_data[
                wildlife_data["Species"] == selected_species
            ].sort_values("Year")

            first_record = species_data.iloc[0]
            last_record = species_data.iloc[-1]

            first_population = first_record["Population"]
            last_population = last_record["Population"]

            first_year = first_record["Year"]
            last_year = last_record["Year"]

            annual_change = (
                (last_population - first_population)
                / (last_year - first_year)
            )

            st.subheader(
                f"Population Analysis: {selected_species}"
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Starting Population",
                    f"{first_population:,.0f}"
                )

            with col2:
                st.metric(
                    "Latest Population",
                    f"{last_population:,.0f}"
                )

            with col3:
                st.metric(
                    "Average Yearly Change",
                    f"{annual_change:,.1f}"
                )

            st.markdown("---")

            st.subheader("📈 Historical Population Trend")

            fig = px.line(
                species_data,
                x="Year",
                y="Population",
                markers=True,
                title=f"{selected_species} Population (2018–2024)"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#252A2D",
                plot_bgcolor="#252A2D",
                font_color="#F4F0E8"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.markdown("---")

            st.subheader("⚠️ Extinction Risk Estimation")

            st.write(
                "Conservation Status: "
                + last_record["Conservation_Status"]
            )

            if annual_change < 0:

                years_remaining = (
                    last_population / abs(annual_change)
                )

                estimated_year = int(
                    last_year + years_remaining
                )

                st.warning(
                    "The population is decreasing based on "
                    "the available records."
                )

                st.metric(
                    "Estimated Year Population Could Reach Zero",
                    estimated_year
                )

                st.info(
                    "This estimate assumes the same average yearly "
                    "decline continues. Actual wildlife populations "
                    "may change."
                )

            elif annual_change > 0:

                st.success(
                    "The population is increasing based on "
                    "the available records."
                )

                st.info(
                    "No decline-based extinction countdown can be "
                    "calculated from the current population trend."
                )

            else:

                st.warning(
                    "The population has remained unchanged."
                )

                st.info(
                    "More population data is needed to estimate "
                    "a future trend."
                )

            st.caption(
                "This is an educational estimate based on sample data, "
                "not an official scientific extinction prediction."
            )
                # CONSERVATION STATUS
        elif page == "Conservation Status":

            st.title("🌿 Conservation Status")

            st.write(
                "Explore wildlife species according to "
                "their conservation categories."
            )

            st.markdown("---")

            st.subheader("🔎 Select Conservation Category")

            status_list = sorted(
                wildlife_data["Conservation_Status"].unique()
            )

            selected_status = st.selectbox(
                "Choose a conservation status:",
                status_list
            )

            status_data = wildlife_data[
                wildlife_data["Conservation_Status"] == selected_status
            ]

            total_species = status_data["Species"].nunique()

            st.markdown("---")

            st.metric(
                "🐾 Total Species",
                total_species
            )

            st.subheader(
                "🐾 Species with " + selected_status + " Status"
            )

            latest_records = status_data.sort_values(
                "Year"
            ).groupby("Species").tail(1)

            st.dataframe(
                latest_records,
                use_container_width=True,
                hide_index=True
            )
         
                    # WILDLIFE PREDICTION
        elif page == "Wildlife Prediction":

            st.title("🔮 Wildlife Prediction")

            st.write(
                "Explore the future of wildlife populations "
                "through machine learning."
            )

            st.markdown("---")

            st.subheader("🐾 Predict Future Wildlife Population")

            # Select animal species
            species_list = sorted(wildlife_data["Species"].unique())

            selected_species = st.selectbox(
                "Select Animal Species",
                species_list
            )

            # Get available regions for the selected species
            species_regions = wildlife_data[
                wildlife_data["Species"] == selected_species
            ]["Region"].unique()

            selected_region = st.selectbox(
                "Select Region",
                sorted(species_regions)
            )

            # Select prediction year
            latest_year = int(wildlife_data["Year"].max())

            prediction_year = st.number_input(
                "Select Prediction Year",
                min_value=latest_year + 1,
                max_value=latest_year + 26,
                value=latest_year + 3,
                step=1
            )

            st.markdown("---")

            # Predict population
            if st.button("🔍 Predict Population"):

                predicted_population = predict_population(
                    selected_species,
                    selected_region,
                    int(prediction_year)
                )

                if predicted_population is None:

                    st.error(
                        "Not enough historical records "
                        "to predict this animal's population."
                    )

                else:

                    st.success(
                        f"Estimated population of {selected_species} "
                        f"in {prediction_year}:"
                    )

                    st.metric(
                        "Predicted Population",
                        f"{predicted_population:,}"
                    )

                    st.caption(
                        "This is an educational estimate calculated "
                        "using Linear Regression on historical sample "
                        "data. It is not an official scientific forecast."
                    )

        # ABOUT PROJECT

        elif page == "About Project":

            st.title("ℹ️ About Wildlife Explorer")

            st.write(
                "Wildlife Explorer is a wildlife population "
                "monitoring and extinction risk analysis project."
            )

            st.markdown("---")

            # Project Overview
            st.subheader("🌍 Project Overview")

            st.write(
                "This project explores wildlife population data "
                "to understand changes in animal populations, "
                "conservation categories, and possible extinction risks."
            )

            # Project Objectives
            st.subheader("🎯 Project Objectives")

            st.markdown("""
            - Monitor wildlife population changes.
            - Explore different animal species.
            - Understand conservation statuses.
            - Analyze population trends.
            - Estimate possible extinction timelines.
            - Support wildlife conservation awareness.
            """)

            st.markdown("---")

            # Technologies Used
            st.subheader("💻 Technologies Used")

            col1, col2, col3 = st.columns(3)

            col1.info("🐍 Python")

            col2.info("📊 Pandas")

            col3.info("🌐 Streamlit")

            st.markdown("---")

            # Main Features
            st.subheader("🐾 Main Features")

            st.write("""
            **1. Wildlife Dashboard**

            Overview of wildlife population information.

            **2. Animal Records**

            Search and explore individual animal species.

            **3. Population Analysis**

            Interactive charts showing population changes.

            **4. Extinction Countdown**

            Educational estimates based on population trends.

            **5. Conservation Status**

            Explore animals according to their conservation categories.
            """)

            st.markdown("---")

            st.success(
                "Protect Wildlife, Protect Our Future! 🌍"
            )