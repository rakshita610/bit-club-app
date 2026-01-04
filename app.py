import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="BIT Club Hub", layout="wide")
st.title("🚀 BIT Club Hub")

# Store data in session (persists during Colab session)
if 'ideas' not in st.session_state:
    st.session_state.ideas = []
if 'schedule' not in st.session_state:
    st.session_state.schedule = []

# Sidebar navigation
page = st.sidebar.selectbox("Navigate", ["📚 Materials", "📅 Schedule", "🏆 Competitions", "💡 Ideas"])

if page == "💡 Ideas":
    st.header("Weekly Business Ideas 💡")
    
    # Submit new idea
    with st.form("idea_form"):
        name = st.text_input("Your Name/Email")
        idea = st.text_area("Your business idea!")
        submit = st.form_submit_button("🚀 Submit Idea")
        
        if submit and idea and name:
            st.session_state.ideas.append({
                'Name': name,
                'Idea': idea[:100] + "..." if len(idea) > 100 else idea,
                'Date': datetime.now().strftime("%Y-%m-%d %H:%M")
            })
            st.success("✅ Idea submitted to club!")
            st.rerun()
    
    # Show all ideas
    if st.session_state.ideas:
        st.subheader("All Ideas")
        df = pd.DataFrame(st.session_state.ideas)
        st.dataframe(df, use_container_width=True)

elif page == "📅 Schedule":
    st.header("Club Schedule & Competitions")
    
    with st.form("schedule_form"):
        event = st.text_input("Event/Competition Name")
        date = st.date_input("Date")
        details = st.text_area("Details/Location")
        add_event = st.form_submit_button("📅 Add Event")
        
        if add_event and event:
            st.session_state.schedule.append({
                'Event': event,
                'Date': str(date),
                'Details': details
            })
            st.success("✅ Event added!")
            st.rerun()
    
    if st.session_state.schedule:
        df = pd.DataFrame(st.session_state.schedule)
        st.dataframe(df, use_container_width=True)

elif page == "🏆 Competitions":
    st.markdown("""
    ## Upcoming Competitions
    
    - **Jan 15**: National Business Pitch Competition
    - **Feb 10**: Tech Hackathon @ NUS
    - **Mar 5**:  Singapore Innovation Challenge
    """)

st.sidebar.markdown("---")
st.sidebar.markdown("**BIT Club App** 🎓")
