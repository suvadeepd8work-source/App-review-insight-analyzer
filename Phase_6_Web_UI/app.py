import streamlit as st
import os
import sys
import subprocess
import json

# Setup paths
ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
MAIN_SCRIPT = os.path.join(ROOT_DIR, 'main.py')
WEEKLY_PULSE_FILE = os.path.join(ROOT_DIR, 'Phase_4_Note_Generator', 'output', 'weekly_pulse.md')

st.set_page_config(page_title="GROWW Pulse Analyzer", page_icon="📈", layout="wide")

st.title("📈 GROWW Review Insight Analyzer")
st.markdown("Automated pipeline to scrape, clean, theme, and distribute Play Store reviews.")

# Sidebar for controls
st.sidebar.header("Pipeline Controls")

phase_selection = st.sidebar.selectbox(
    "Select Phase to Run",
    [
        "0 - Run Full Pipeline",
        "1 - Data Acquisition (Scrape)",
        "2 - Processing & PII Scrubbing",
        "3 - Theme Engine (Groq LLM)",
        "4 - Note Generation",
        "5 - Email Delivery"
    ]
)

receiver_email = st.sidebar.text_input("Recipient Email (Phase 5)")
receiver_name = st.sidebar.text_input("Recipient Name (Phase 5)")

if st.sidebar.button("Execute Pipeline"):
    phase_num = int(phase_selection.split(" ")[0])
    
    if phase_num in [0, 5] and not receiver_email:
        st.sidebar.error("Recipient Email is required for Phase 5 or Full Pipeline.")
    else:
        st.sidebar.info(f"Running Phase {phase_num}...")
        
        cmd = [sys.executable, MAIN_SCRIPT, "--phase", str(phase_num)]
        if receiver_email:
            cmd.extend(["--email", receiver_email])
        if receiver_name:
            cmd.extend(["--name", receiver_name])
            
        with st.spinner(f"Executing Phase {phase_num}... check terminal for detailed logs."):
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, check=True)
                st.sidebar.success(f"Phase {phase_num} completed successfully!")
                with st.expander("Show Execution Logs", expanded=False):
                    st.text(result.stdout)
            except subprocess.CalledProcessError as e:
                st.sidebar.error(f"Execution failed!")
                with st.expander("Show Error Logs", expanded=True):
                    st.text(e.stderr or e.stdout)

st.divider()

st.header("📄 Latest Weekly Pulse")
if os.path.exists(WEEKLY_PULSE_FILE):
    with open(WEEKLY_PULSE_FILE, 'r', encoding='utf-8') as f:
        md_content = f.read()
    st.markdown(md_content)
else:
    st.info("No Weekly Pulse generated yet. Run Phase 4 or the Full Pipeline to generate one.")
