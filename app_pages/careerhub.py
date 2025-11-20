import streamlit as st

# =========================================================
# MASSIVELY EXPANDED CAREER DATABASE (40+ careers)
# =========================================================
CAREER_DATA = {

    "Software & Engineering": [
        {"title": "Software Engineer",
         "details": "Designs, builds and maintains applications, APIs, and backend systems."},

        {"title": "Frontend Developer",
         "details": "Builds user interfaces with React, Vue, HTML/CSS and JavaScript."},

        {"title": "Backend Developer",
         "details": "Creates databases, server logic, authentication and APIs."},

        {"title": "Full-Stack Developer",
         "details": "Works on both frontend and backend systems."},

        {"title": "Mobile App Developer",
         "details": "Develops Android & iOS applications using Flutter, Kotlin or Swift."},

        {"title": "DevOps Engineer",
         "details": "Manages CI/CD pipelines, servers, Linux systems and deployments."},

        {"title": "Cloud Engineer",
         "details": "Works with AWS, Azure, or Google Cloud infrastructure."},

        {"title": "Game Developer",
         "details": "Creates games using Unity, Unreal Engine, Godot."},
    ],

    "Data & AI": [
        {"title": "Data Scientist",
         "details": "Builds predictive models and analyzes large datasets."},

        {"title": "Machine Learning Engineer",
         "details": "Develops and deploys ML algorithms in production."},

        {"title": "Data Analyst",
         "details": "Creates dashboards and interprets data for insights."},

        {"title": "AI Researcher",
         "details": "Studies and develops new artificial intelligence techniques."},

        {"title": "Deep Learning Engineer",
         "details": "Works on neural networks, image recognition and NLP."},

        {"title": "Business Intelligence Analyst",
         "details": "Uses data tools to support business strategy."},
    ],

    "Cybersecurity": [
        {"title": "Cybersecurity Analyst",
         "details": "Monitors systems, detects threats and prevents cyber attacks."},

        {"title": "Penetration Tester (Ethical Hacker)",
         "details": "Runs vulnerability tests and simulates real attacks."},

        {"title": "Security Engineer",
         "details": "Builds secure architectures and security tools."},

        {"title": "SOC Analyst (Security Operations Center)",
         "details": "Monitors alerts, logs and responds to incidents."},

        {"title": "Risk & Compliance Officer",
         "details": "Ensures organizations meet security standards."},
    ],

    "IT Networking & Hardware": [
        {"title": "Network Engineer",
         "details": "Manages routers, switches, firewalls and LAN/WAN systems."},

        {"title": "IT Support Specialist",
         "details": "Solves hardware and software problems for users."},

        {"title": "Systems Administrator",
         "details": "Manages servers, Windows/Linux systems and virtualization."},

        {"title": "Cloud Systems Technician",
         "details": "Maintains cloud storage, backups and distributed systems."}
    ],

    "Business & Management": [
        {"title": "Project Manager",
         "details": "Leads and manages technical and business projects."},

        {"title": "Product Manager",
         "details": "Oversees product development and customer requirements."},

        {"title": "Business Analyst",
         "details": "Analyzes business needs and optimizes workflows."},

        {"title": "Scrum Master",
         "details": "Facilitates agile development teams and processes."},
    ],

    "Creative & Design": [
        {"title": "UI/UX Designer",
         "details": "Designs user interfaces, experiences and prototypes."},

        {"title": "Graphic Designer",
         "details": "Creates branding, posters, social media content and visuals."},

        {"title": "Animator",
         "details": "Produces 2D/3D animations, motion graphics and VFX."},

        {"title": "Video Editor",
         "details": "Edits videos for film, advertising and social media."},
    ],

    "Science & Health": [
        {"title": "Medical Laboratory Scientist",
         "details": "Runs lab tests, diagnoses samples and assists doctors."},

        {"title": "Nurse",
         "details": "Provides patient care in hospitals and clinics."},

        {"title": "Public Health Officer",
         "details": "Manages community health programs and disease control."},
    ],

    "Finance & Economics": [
        {"title": "Accountant",
         "details": "Handles company financial records, taxes and audits."},

        {"title": "Financial Analyst",
         "details": "Evaluates investments, budgets and economic trends."},

        {"title": "Investment Banker",
         "details": "Manages corporate funding, mergers and financial modeling."},
    ],

    "Media & Communication": [
        {"title": "Digital Marketer",
         "details": "Manages social media, ads, SEO and online branding."},

        {"title": "Content Writer",
         "details": "Writes articles, blog posts, scripts and marketing content."},

        {"title": "Journalist",
         "details": "Researches news stories and publishes reports."},
    ],

    "Education & Social Sciences": [
        {"title": "Teacher",
         "details": "Educates students in academic subjects."},

        {"title": "Psychologist",
         "details": "Studies behavior, mental health and therapy."},

        {"title": "Counselor",
         "details": "Guides students through academic and personal decisions."},
    ]
}



# =========================================================
# PAGE RENDER
# =========================================================
def render():

    st.title("Career Hub")
    st.markdown("<div class='fade-in'>", unsafe_allow_html=True)

    # Search + Category filters
    search_query = st.text_input("Search career")
    category_filter = st.selectbox("Category", ["All"] + list(CAREER_DATA.keys()))

    st.markdown("---")

    # Display careers dynamically
    for category, roles in CAREER_DATA.items():

        if category_filter != "All" and category_filter != category:
            continue

        for role in roles:

            title = role["title"]
            details = role["details"]

            # Search filter
            if search_query and search_query.lower() not in title.lower():
                continue

            with st.expander(f"{title}"):
                st.write(details)

    st.markdown("</div>", unsafe_allow_html=True)
