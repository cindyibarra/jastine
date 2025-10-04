# Task Tackler - Streamlit App

A modern, interactive task management and study companion app built with Streamlit, replicating the functionality of your original HTML file.

## Features

- **📊 Dashboard**: Overview of upcoming deadlines, study history, and weekly study hours
- **📅 AI Smart Calendar**: Interactive calendar with today's schedule
- **⏱️ Focus Timer**: Pomodoro-style timer for focused study sessions
- **💪 Motivation Zone**: Daily quotes, streak tracking, and achievement stats

## Installation

1. **Install Python** (if not already installed):
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the App

1. **Navigate to the project directory**:
   ```bash
   cd C:\Users\USER\OneDrive\Documents\jastinemae
   ```

2. **Run the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

3. **Open your browser** and go to the URL shown in the terminal (usually `http://localhost:8501`)

## Usage

### Dashboard
- View upcoming deadlines with priority badges
- Check your study history in a clean table format
- See weekly study hours in an interactive bar chart
- Quick calendar view for the current month

### AI Smart Calendar
- Full calendar view with navigation
- Today's schedule displayed on the right
- Interactive calendar with today highlighted

### Focus Timer
- 25-minute Pomodoro timer
- Start, Pause, and Reset controls
- Visual countdown display
- Completion notification

### Motivation Zone
- Daily inspirational quotes
- Current streak tracking
- Achievement statistics
- Progress visualization

## Customization

You can easily customize the app by modifying:

- **Data**: Update the sample data arrays in `app.py` (deadlines_data, study_history, etc.)
- **Colors**: Modify the CSS styles in the `st.markdown()` sections
- **Timer Duration**: Change `st.session_state.timer_time = 25 * 60` to your preferred duration
- **User Info**: Update the welcome message and user name

## File Structure

```
jastinemae/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── jastinemae.html    # Original HTML file
```

## Troubleshooting

- **Port already in use**: If port 8501 is busy, Streamlit will automatically use the next available port
- **Module not found**: Make sure all dependencies are installed with `pip install -r requirements.txt`
- **App not updating**: Use `Ctrl+C` to stop the app and restart with `streamlit run app.py`

## Features Comparison

| Feature | HTML Version | Streamlit Version |
|---------|-------------|-------------------|
| Dashboard | ✅ | ✅ |
| Calendar | ✅ | ✅ |
| Timer | ✅ | ✅ |
| Motivation | ✅ | ✅ |
| Interactive | Limited | Full |
| Data Management | Static | Dynamic |
| Responsive | CSS | Built-in |

Enjoy using your new Streamlit Task Tackler app! 🚀
