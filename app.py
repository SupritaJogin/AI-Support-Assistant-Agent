import streamlit as st
import uuid
from agent.ticketing import create_ticket

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Customer Support Chatbot", layout="wide")

# ------------------ FAQ ------------------
faq = {
    "refund": "Refund Policy: We provide a full refund within 7 days of purchase if service issues occur.",
    "delivery": "Delivery Time: Standard delivery time is 5–7 business days.",
    "support hours": "Support Working Hours: Customer support is available from 9 AM to 6 PM, Monday to Saturday.",
    "password reset": "Password Reset Process: Click 'Forgot Password' on the login page and follow the instructions to reset your password.",
    "contact": "Contact Support: For manual help, email support@company.com or call +91 9876543210."
}

# ------------------ SESSION STORAGE ------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ------------------ SIDEBAR UI ------------------
st.sidebar.title("Support Ticket")

if st.sidebar.button("Create Ticket"):
    if len(st.session_state.chat_history) > 0:
        last_q, last_a = st.session_state.chat_history[-1]
        ticket_id = create_ticket(last_q, last_a)
        st.sidebar.success(f"Ticket Created Successfully! Ticket ID: {ticket_id}")
    else:
        st.sidebar.warning("Ask a question first before creating a ticket.")

st.sidebar.header("Options")
if st.sidebar.button("Clear Chat"):
    st.session_state.chat_history = []
    st.sidebar.success("Chat cleared!")

# ------------------ MAIN UI ------------------
st.title("📄 Customer Support Chatbot")
st.write("Ask questions about refunds, delivery, support hours, password reset, etc.")

query = st.text_input("Type your question here and press Enter:")

# ------------------ ANSWER LOGIC ------------------
def get_answer(user_query):
    user_query = user_query.lower()
    for key in faq:
        if key in user_query:
            return faq[key]
    return "Sorry, I don't have an answer for that question. A support ticket may help us assist further."

if query:
    answer = get_answer(query)
    st.session_state.chat_history.append((query, answer))

# ------------------ CHAT HISTORY DISPLAY (STYLED) ------------------
for q, a in st.session_state.chat_history:
    st.markdown(f"""
    <div style='padding:12px; margin:10px 0; background:#f4f4f4; border-radius:10px; line-height:1.6'>
        <strong>Q:</strong> {q}<br>
        <strong>A:</strong> {a}
    </div>
    """, unsafe_allow_html=True)
