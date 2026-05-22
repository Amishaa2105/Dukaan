import streamlit as st
from datetime import datetime
import re

# Set up beautiful web layout
st.set_page_config(page_title="Edoofa Data Pipeline", page_icon="📊", layout="wide")

st.title("📊 Edoofa Operational Data Pipeline Engine")
st.subheader("Live Text-Parsing & Ingestion Dashboard")
st.markdown("Designed for the **Tech, Data & Systems Lead** role to eliminate manual data entry.")

# Core Core Parsing Logic
def analyze_lead_locally(raw_message):
    clean_msg = " ".join(raw_message.strip().split())
    
    name_match = re.search(re.escape('] ') + r'([A-Za-z\s]+)(?= Ghana| Nigeria| Kenya| Zimbabwe| Malawi| Zambia|:)', clean_msg)
    name = name_match.group(1).strip() if name_match else "Unknown Student"
    
    countries = ["Ghana", "Zimbabwe", "Zambia", "Malawi", "South Africa", "Nigeria", "Kenya"]
    country = "Unknown"
    for c in countries:
        if c.lower() in clean_msg.lower():
            country = c
            break

    intent = "General Inquiry"
    urgency = "LOW"
    lower_msg = clean_msg.lower()
    
    if "scholarship" in lower_msg:
        intent = "Scholarship Details Request"
    elif "acceptance" in lower_msg or "letter" in lower_msg:
        intent = "Admission / Letter Status Update"
    elif "fee" in lower_msg or "payment" in lower_msg:
        intent = "Payment Processing Issue"

    if "quickly" in lower_msg or "urgent" in lower_msg or "deadline" in lower_msg or "soon" in lower_msg:
        urgency = "CRITICAL"
    elif "check" in lower_msg or "please" in lower_msg:
        urgency = "MEDIUM"

    summary = f"Student requires immediate callback regarding {intent.lower()}."
    return {"name": name, "country": country, "intent": intent, "urgency": urgency, "summary": summary}

# UI Layout Components
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📥 Paste Raw WhatsApp/Chat Export Log:")
    sample_text = """[22/05/26, 09:12:05] Samuel Mensah Ghana: Hello sir, I am writing from Accra. I submitted my scholarship forms last week but I have not gotten my official acceptance letter confirmation yet. The deadline is closing soon. Please check my status quickly!"""
    user_input = st.text_area("Input Chat Log:", value=sample_text, height=200)
    run_pipeline = st.button("🚀 Process & Ingest Lead Data")

with col2:
    st.markdown("### 📋 Structured Output (Database Ready)")
    if run_pipeline and user_input:
        metrics = analyze_lead_locally(user_input)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Displaying data cleanly on screen
        st.success("✓ Log processed with extreme data discipline.")
        st.metric(label="Ingestion Timestamp", value=timestamp)
        st.text_input("Student Name", value=metrics["name"])
        st.text_input("Target Footprint Country", value=metrics["country"])
        st.text_input("Operational Intent", value=metrics["intent"])
        
        # Color coding urgency status dynamically
        if metrics["urgency"] == "CRITICAL":
            st.error(f"Urgency Level: {metrics['urgency']} (High Risk Account)")
        else:
            st.info(f"Urgency Level: {metrics['urgency']}")
            
        st.text_area("AI Generated Operational Summary", value=metrics["summary"])