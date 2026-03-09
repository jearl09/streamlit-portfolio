import streamlit as st
import pandas as pd
import numpy as np
import time
from datetime import datetime

# Page configuration - must be the first Streamlit command
st.set_page_config(
    page_title="Earl's Autobiography & Portfolio",
    page_icon="🌟",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #4B8BBE;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #306998;
        margin-top: 1rem;
    }
    .project-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .skill-tag {
        background-color: #4B8BBE;
        color: white;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        display: inline-block;
        margin: 0.2rem;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio("Go to", ["🏠 Home", "📖 Autobiography", "💼 Portfolio", "📬 Contact"])

# Sidebar personal info (always visible)
st.sidebar.markdown("---")
st.sidebar.image("https://lh3.googleusercontent.com/a/ACg8ocJl2T3JiidML45BHnb56sbd6TOoeoJ0P_CLZVjKlQUlMdj4pR6r=s288-c-no", width=150)
st.sidebar.markdown("### John Earl Mandawe")
st.sidebar.markdown("📞 09542488716")
st.sidebar.markdown("📍 Mandaue, Cebu, Philippines")
st.sidebar.markdown("[![LinkedIn](https://img.shields.io/badge/LinkedIn-blue?style=flat&logo=linkedin&labelColor=blue)](https://linkedin.com) [![GitHub](https://img.shields.io/badge/GitHub-black?style=flat&logo=github&labelColor=black)](https://github.com)")

# Home page
if page == "🏠 Home":
    st.markdown("<h1 class='main-header'>John Earl Mandawe</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #555;'>Full-Stack Developer | IT Student | Tech Enthusiast</h3>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Expected Graduation", "May 2026", "CIT-U")
    with col2:
        st.metric("Core Projects", 3, "Active dev")
    with col3:
        st.metric("Current Roles", 2, "Internships")
    
    st.markdown("---")
    st.markdown("## 🚀 Quick Overview")
    
    # Tabs for different sections
    tab1, tab2, tab3 = st.tabs(["About", "Skills", "Highlights"])
    
    with tab1:
        st.markdown("""
        I am a passionate IT student from Mandaue, Cebu, currently studying at the **Cebu Institute of Technology - University**. 
        
        I specialize in full-stack web development, bringing ideas to life through code. Outside of my academic and professional projects, I'm a big Linux enthusiast—frequently tweaking my dual-boot setups and exploring distributions like Arch and Pop!_OS. 
        
        When I need to unwind, I'm usually gaming (Valorant, Minecraft, Trove), reading the *Pride and Prejudice* manga, or finding new wallpapers for my Xiaomi 2K monitor. (And yes, I am a huge fan of Snoopy!)
        """)
        if st.button("Learn more about me"):
            st.balloons()
            st.success("Check out the Autobiography section to see my journey!")
    
    with tab2:
        skills = ["React", "Spring Boot", "Full-Stack Development", "Linux (Arch/Pop!_OS)", "System Architecture"]
        for skill in skills:
            st.markdown(f"<span class='skill-tag'>{skill}</span>", unsafe_allow_html=True)
        st.progress(80, text="Continuous Learning & Development")
    
    with tab3:
        st.markdown("💻 **Developing 'Aktivklass' and 'CAFS' platforms**")
        st.markdown("🏢 **Software Development Intern for Project Talent IQ**")
        st.markdown("📊 **Data Annotator Freelancer at Innodata**")

# Autobiography page
elif page == "📖 Autobiography":
    st.markdown("<h1 class='main-header'>My Story</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.image("https://via.placeholder.com/200/306998/FFFFFF?text=Timeline", use_column_width=True)
    with col2:
        st.markdown("## Education")
        with st.expander("🎓 Cebu Institute of Technology - University (Expected Graduation: May 15, 2026)"):
            st.write("Currently pursuing my degree, focusing on full-stack web development, system architecture, and modern software engineering practices.")
    
    st.markdown("## Work Experience")
    with st.expander("💼 Software Development Intern | Project Talent IQ (March 2026 - Present)"):
        st.write("- Collaborating with a software development team to implement features and reach milestones for Project Talent IQ.")
    with st.expander("💼 Freelancer / Data Annotator | Innodata (Feb 2026 - Present)"):
        st.write("- Handling detailed OJT tasks including image and video object picking to train machine learning models.")
    
    st.markdown("## 📅 Life Milestones")
    year = st.slider("Select a year to see what happened:", 2023, 2026, 2026)
    milestones = {
        2023: "Deepened my interest in full-stack web development and Linux operating systems.",
        2024: "Started laying the groundwork for personal web projects.",
        2025: "Began serious development on the Centralized Academic Forms (CAFS) and Aktivklass platforms.",
        2026: "Started dual OJT internships (Innodata & Talent IQ), migrated my dual-boot setup, and upgraded my rig with a new 27-inch 2K monitor!"
    }
    if year in milestones:
        st.success(f"In {year}: {milestones[year]}")
    else:
        st.info(f"Continuing to build and learn throughout {year}.")
    
    if st.button("🎉 Reveal a fun fact about me"):
        st.snow()
        st.info("I meticulously maintain a dual-boot setup on my ASUS TUF Dash F15, and I've recently been navigating the jump to Arch Linux!")

# Portfolio page
elif page == "💼 Portfolio":
    st.markdown("<h1 class='main-header'>My Projects</h1>", unsafe_allow_html=True)
    
    categories = ["All", "Web Dev", "Software Engineering"]
    selected_category = st.selectbox("Filter by category:", categories)
    
    projects = [
        {
            "title": "Aktivklass",
            "category": "Web Dev",
            "image": "https://via.placeholder.com/400x200/4B8BBE/FFFFFF?text=Aktivklass",
            "description": "A comprehensive full-stack web application designed for seamlessly managing classes and grades.",
            "tech": ["React", "Spring Boot"],
            "link": "#",
            "metrics": {"Status": "In Dev", "Type": "Full-Stack"}
        },
        {
            "title": "Centralized Academic Forms (CAFS)",
            "category": "Web Dev",
            "image": "https://via.placeholder.com/400x200/306998/FFFFFF?text=CAFS",
            "description": "A unified online platform created to streamline and manage academic form requests efficiently.",
            "tech": ["Frontend", "Backend"],
            "link": "#",
            "metrics": {"Goal": "Efficiency", "Scope": "Academic"}
        },
        {
            "title": "DriveSafe",
            "category": "Software Engineering",
            "image": "https://via.placeholder.com/400x200/FFD43B/FFFFFF?text=DriveSafe",
            "description": "A robust backup engine featuring a dedicated repository and interactive dashboard.",
            "tech": ["Systems Design", "Backend"],
            "link": "#",
            "metrics": {"Type": "Engine", "Feature": "Dashboard"}
        }
    ]
    
    filtered = [p for p in projects if selected_category == "All" or p["category"] == selected_category]
    
    cols = st.columns(2)
    for i, project in enumerate(filtered):
        with cols[i % 2]:
            st.markdown(f"<div class='project-card'>", unsafe_allow_html=True)
            st.image(project["image"], use_column_width=True)
            st.markdown(f"### {project['title']}")
            st.markdown(f"*{project['category']}*")
            st.write(project["description"])
            st.markdown("**Tech stack:** " + ", ".join(project["tech"]))
            
            mcol1, mcol2 = st.columns(2)
            for j, (key, value) in enumerate(project["metrics"].items()):
                if j % 2 == 0:
                    mcol1.metric(key, value)
                else:
                    mcol2.metric(key, value)
            
            st.markdown(f"[🔗 View Project Repository]({project['link']})")
            st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("## 📊 Project Analytics")
    chart_data = pd.DataFrame({
        'Category': ['Web Dev', 'Software Engineering'],
        'Count': [2, 1]
    })
    st.bar_chart(chart_data.set_index('Category'))

# Contact page
elif page == "📬 Contact":
    st.markdown("<h1 class='main-header'>Get in Touch</h1>", unsafe_allow_html=True)
    
    with st.form("contact_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Your Name", placeholder="Jane Doe")
        with col2:
            email = st.text_input("Your Email", placeholder="jane@example.com")
        
        subject = st.text_input("Subject", placeholder="Project inquiry or Collaboration")
        message = st.text_area("Message", height=150)
        
        rating = st.slider("How would you rate my portfolio app? (1-5)", 1, 5, 5)
        
        submitted = st.form_submit_button("Send Message")
        if submitted:
            if name and email and message:
                st.success(f"Thanks {name}! Your message has been sent. You rated this {rating}/5 ⭐")
                st.balloons()
            else:
                st.error("Please fill in all fields.")
    
    st.markdown("---")
    st.markdown("## 📍 Find me elsewhere")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("[![Twitter](https://img.shields.io/badge/Twitter-1DA1F2?style=for-the-badge&logo=twitter&logoColor=white)](https://twitter.com)")
    with col2:
        st.markdown("[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com)")
    with col3:
        st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com)")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("Built with ❤️ using Streamlit")
st.sidebar.caption(f"Last updated: {datetime.now().strftime('%B %d, %Y')}")