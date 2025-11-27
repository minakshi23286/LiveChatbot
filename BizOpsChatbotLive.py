import streamlit as st
from openai import OpenAI


# Function to enhance the prompt
def enhance_prompt(api_key, business, ops, time_spent, solutions):
    instruction = (
        "Recommend automated solutions existing in market : Provider, solution provided, pricing\n"
            "1) Improve clarity and completeness\n"
            "2) Ask ONE clarifying question\n"
            "3) Specify output format : Table format showing 3 providers comparison\n"
    )

    user_input = f"Business: {business}\nOperations: {ops}\nTime Spent: {time_spent}"
    final_prompt = f"{instruction}\n\n{user_input}"

    try:
        # Initialize client with the API key
        client = OpenAI(api_key=api_key)

        # Create a chat completion with the updated API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": final_prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"


st.set_page_config(page_title="Automate Biz OPs", page_icon="📝")
st.title("📝 Automate Biz OPs — Automate your business operations")
st.caption("Demo Mode - Learn how to structure better prompts!")


# Streamlit UI
def main():
    st.title("Biz Ops Automation")
    st.write("Solutions for business operations")

    # Sidebar for API key input
    st.sidebar.header("Settings")
    api_key = st.sidebar.text_input("Enter your OpenAI API Key", type="password")

    st.subheader("Tell me about your business")
    business = st.text_input("Business Field", value="Jwellary makeing, handmade products, fashion etc")
    ops = st.text_area("Operations problems", value="Orders on social platfoem; Lost orders; Payment Tracking cash, bank transfers: Maunal follow ups for conversion and Pending payments")
    time_spent = st.text_area("Time Spent", value="6hrs per week")
    solutions = st.text_area("Looking for", value="Automated solutions to save operations time by 90%")

    st.subheader("Top 3 challenging tasks and ONE thing you want to fix")
    draft = st.text_area("Challenges:", height=140)

    if st.button("Recommend solutions"):
        if not api_key:
            st.warning("Please enter your OpenAI API key in the sidebar.")
        elif business and ops and time_spent and solutions:
            with st.spinner("Looking for solutions..."):
                enhanced_prompt = enhance_prompt(api_key, business, ops, time_spent, solutions)

                if enhanced_prompt.startswith("Error:"):
                    st.error(enhanced_prompt)
                else:
                    st.subheader("Enhanced Prompt:")
                    st.code(enhanced_prompt, language="markdown")
        else:
            st.warning("Please fill in all fields before generating.")


    if __name__ == "__main__":
         main()

    st.info("💡 This is demo-live mode showing the Business problems and solutions available. In live mode, AI would generate the actual enhanced prompt!")






