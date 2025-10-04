import streamlit as st
import pandas as pd
import datetime
import time
import calendar
from datetime import date, timedelta
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    .card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    
    .timer-display {
        font-size: 4rem;
        font-weight: bold;
        text-align: center;
        color: #333;
        font-family: 'Courier New', monospace;
        margin: 2rem 0;
    }
    
    .motivation-quote {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 15px;
        border-left: 5px solid #667eea;
        margin: 1rem 0;
        font-style: italic;
        font-size: 1.2rem;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1rem;
        margin-top: 1rem;
    }
    
    .stat-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: bold;
        color: #667eea;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        color: #6c757d;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Dashboard'

# Sample data
deadlines_data = [
    {"subject": "System Fundamentals", "date": "Oct 5, 2025", "badge": "Tomorrow"},
    {"subject": "Application Devt.", "date": "Oct 6, 2025", "badge": "2 days"},
    {"subject": "Rizal", "date": "Oct 4, 2025", "badge": "Today"}
]

study_history = [
    {"date": "Sept 29", "subject": "System Fundamentals", "hours": 4},
    {"date": "Oct 2", "subject": "Application Devt.", "hours": 7},
    {"date": "Oct 1", "subject": "Rizal", "hours": 2}
]

weekly_hours = [4, 5, 6, 7, 8, 9, 10]
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

schedule_data = [
    {"time": "10:00 AM", "task": "System Fundamentals"},
    {"time": "01:00 PM", "task": "Application Making"},
    {"time": "07:00 PM", "task": "Rizal History"},
    {"time": "09:00 PM", "task": "Review & Planning"}
]

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    width: 50px; height: 50px; border-radius: 10px; 
                    display: flex; align-items: center; justify-content: center; 
                    color: white; font-weight: bold; font-size: 18px; margin: 0 auto 1rem;">
            TT
        </div>
        <h1 style="color: #333; margin: 0;">Task Tackler</h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak card
    st.markdown("""
    <div class="streak-card">
        <div style="font-size: 14px; opacity: 0.9; margin-bottom: 5px;">Current Streak</div>
        <div style="font-size: 32px; font-weight: 700; margin-bottom: 10px;">3 Days</div>
        <div style="font-size: 24px;">🔥</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    st.markdown("### Main Menu")
    
    if st.button("📊 Dashboard", use_container_width=True):
        st.session_state.current_page = 'Dashboard'
        st.rerun()
    
    if st.button("📅 AI Smart Calendar", use_container_width=True):
        st.session_state.current_page = 'Calendar'
        st.rerun()
    
    if st.button("⏱️ Focus Timer", use_container_width=True):
        st.session_state.current_page = 'Timer'
        st.rerun()
    
    if st.button("💪 Motivation Zone", use_container_width=True):
        st.session_state.current_page = 'Motivation'
        st.rerun()

# Main content
st.markdown(f"""
<div class="main-header">
    <h1 style="margin: 0;">{st.session_state.current_page}</h1>
    <p style="margin: 0.5rem 0 0;">Welcome back, Jastine Mae Siega!</p>
</div>
""", unsafe_allow_html=True)

# Dashboard Page
if st.session_state.current_page == 'Dashboard':
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("### 📅 Upcoming Deadlines")
        for deadline in deadlines_data:
            with st.container():
                col_a, col_b = st.columns([3, 1])
                with col_a:
                    st.write(f"**{deadline['subject']}**")
                    st.write(f"Due: {deadline['date']}")
                with col_b:
                    st.markdown(f"<span style='background: #ff6b6b; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;'>{deadline['badge']}</span>", unsafe_allow_html=True)
                st.divider()
        
        # Study History
        st.markdown("### 📚 Study History")
        df_history = pd.DataFrame(study_history)
        st.dataframe(df_history, use_container_width=True, hide_index=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("### 📊 Weekly Study Hours")
        fig = px.bar(x=days, y=weekly_hours, 
                    title="Study Hours This Week",
                    labels={'x': 'Day', 'y': 'Hours'})
        fig.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # Mini Calendar
        st.markdown("### 🤖 AI Smart Calendar")
        current_date = datetime.date.today()
        cal = calendar.monthcalendar(current_date.year, current_date.month)
        
        # Create calendar display
        cal_html = f"<div style='text-align: center; margin-bottom: 1rem;'><strong>{current_date.strftime('%B %Y')}</strong></div>"
        cal_html += "<div style='display: grid; grid-template-columns: repeat(7, 1fr); gap: 5px;'>"
        
        # Day headers
        for day in ['S', 'M', 'T', 'W', 'T', 'F', 'S']:
            cal_html += f"<div style='padding: 10px; background: #f8f9fa; text-align: center; font-weight: bold;'>{day}</div>"
        
        # Calendar days
        for week in cal:
            for day in week:
                if day == 0:
                    cal_html += "<div style='padding: 10px; text-align: center;'></div>"
                else:
                    is_today = day == current_date.day
                    bg_color = "#667eea" if is_today else "#f8f9fa"
                    text_color = "white" if is_today else "black"
                    cal_html += f"<div style='padding: 10px; background: {bg_color}; color: {text_color}; text-align: center; border-radius: 5px;'>{day}</div>"
        
        cal_html += "</div>"
        st.markdown(cal_html, unsafe_allow_html=True)

# Calendar Page
elif st.session_state.current_page == 'Calendar':
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📅 AI Smart Calendar")
        current_date = datetime.date.today()
        cal = calendar.monthcalendar(current_date.year, current_date.month)
        
        # Calendar navigation
        col_prev, col_month, col_next = st.columns([1, 2, 1])
        with col_prev:
            if st.button("‹ Previous"):
                pass  # Add month navigation logic
        with col_month:
            st.markdown(f"<div style='text-align: center; font-size: 18px; font-weight: bold;'>{current_date.strftime('%B %Y')}</div>", unsafe_allow_html=True)
        with col_next:
            if st.button("Next ›"):
                pass  # Add month navigation logic
        
        # Full calendar display
        cal_html = "<div style='display: grid; grid-template-columns: repeat(7, 1fr); gap: 8px; margin-top: 1rem;'>"
        
        # Day headers
        for day in ['S', 'M', 'T', 'W', 'T', 'F', 'S']:
            cal_html += f"<div style='padding: 15px 5px; background: #f8f9fa; text-align: center; font-weight: bold; border-radius: 8px;'>{day}</div>"
        
        # Calendar days
        for week in cal:
            for day in week:
                if day == 0:
                    cal_html += "<div style='padding: 15px 5px; text-align: center; min-height: 60px;'></div>"
                else:
                    is_today = day == current_date.day
                    bg_color = "#667eea" if is_today else "#f8f9fa"
                    text_color = "white" if is_today else "black"
                    cal_html += f"<div style='padding: 15px 5px; background: {bg_color}; color: {text_color}; text-align: center; border-radius: 8px; min-height: 60px; display: flex; align-items: center; justify-content: center;'>{day}</div>"
        
        cal_html += "</div>"
        st.markdown(cal_html, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 📋 Today's Schedule")
        for schedule in schedule_data:
            with st.container():
                col_time, col_task = st.columns([1, 2])
                with col_time:
                    st.write(f"**{schedule['time']}**")
                with col_task:
                    st.write(schedule['task'])
                st.divider()

# Timer Page
elif st.session_state.current_page == 'Timer':
    st.markdown("### ⏱️ Focus Timer")
    st.markdown('<div style="text-align: center; font-size: 18px; color: #6c757d; margin-bottom: 2rem; font-style: italic;">Focus now, succeed later!</div>', unsafe_allow_html=True)
    
    # Timer display
    minutes = st.session_state.timer_time // 60
    seconds = st.session_state.timer_time % 60
    timer_display = f"{minutes:02d}:{seconds:02d}"
    
    st.markdown(f'<div class="timer-display">{timer_display}</div>', unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Start", use_container_width=True, type="primary"):
            st.session_state.timer_running = True
            st.rerun()
    
    with col2:
        if st.button("Pause", use_container_width=True):
            st.session_state.timer_running = False
            st.rerun()
    
    with col3:
        if st.button("Reset", use_container_width=True):
            st.session_state.timer_running = False
            st.session_state.timer_time = 25 * 60
            st.rerun()
    
    # Timer logic
    if st.session_state.timer_running:
        time.sleep(1)
        if st.session_state.timer_time > 0:
            st.session_state.timer_time -= 1
            st.rerun()
        else:
            st.session_state.timer_running = False
            st.success("Focus session completed! 🎉")

# Motivation Page
elif st.session_state.current_page == 'Motivation':
    st.markdown("### 💪 Motivation Zone")
    
    # Daily quote
    st.markdown("""
    <div class="motivation-quote">
        "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating."
        <div style="font-weight: 600; color: #667eea; margin-top: 1rem;">Daily Quote of the Day</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak motivation
    st.markdown("""
    <div style="background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); color: white; padding: 25px; border-radius: 15px; margin: 1rem 0; text-align: center;">
        <div style="font-size: 24px; font-weight: 700; margin-bottom: 10px;">Day 3 Streak - Keep going! 🔥</div>
        <div>You're building amazing habits!</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats grid
    st.markdown("""
    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-value">2</div>
            <div class="stat-label">Tasks Completed</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">9</div>
            <div class="stat-label">Total Study Time</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">87%</div>
            <div class="stat-label">Focus Rate</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">12</div>
            <div class="stat-label">Goals Achieved</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6c757d; padding: 1rem;">
    Task Tackler - Your Personal Study Companion
</div>
""", unsafe_allow_html=True)
