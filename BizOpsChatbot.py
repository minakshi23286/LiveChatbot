import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Automate Biz OPs", page_icon="📝")
st.title("📝 Automate Biz OPs — Automate your business operations")
st.caption("Demo Mode - Learn how to structure better prompts!")

st.subheader("Tell me about your business")
business = st.text_input("Business Field", value="Jwellary makeing, handmade products, fashion etc")
ops = st.text_area("Operations problems", value="Orders on social platfoem; Lost orders; Payment Tracking cash, bank transfers: Maunal follow ups for conversion and Pending payments")
time_spent = st.text_area("Time Spent", value="6hrs per week")
solutions = st.text_area("Looking for", value="Automated solutions to save operations time by 90%")

st.subheader("Top 3 challenging tasks and ONE thing you want to fix")
draft = st.text_area("Challenges:", height=140)

if st.button("Recommend solutions"):
    if not draft.strip():
        st.warning("Please enter a challenges and key problem")
    else:
        # Demo output - shows structured approach
        instruction = (
            "Recommend automated solutions existing in market : Provider, solution provided, pricing\n"
            "1) Improve clarity and completeness\n"
            "2) Ask ONE clarifying question\n"
            "3) Specify output format (3 bullets, ≤12 words each)\n"
        )
        demo_output = (
            f"Business: {business}\n"
            f"Challenges in operations: {ops}\n"
            f"Time Spent today: {time_spent}\n\n"
            f"Key problems:\n{draft}\n\n"
            "OUTPUT FORMAT:\n- 3 concise bullets\n- 1 clarifying question"
        )

        




        
        st.success("Automated solutions (Demo Mode)")
        st.code(instruction + "\n" + demo_output, language="markdown")
        
        st.info("💡 This is demo mode showing the Business problems and solutions available. In live mode, AI would generate the actual enhanced prompt!")



