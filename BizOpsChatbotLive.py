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

    user_input = f"Business: {business}\nOperations: {ops}\nTime Spent: {time_spent}\nLooking for: {solutions}"
    final_prompt = f"{instruction}\n\n{user_input}"

    try:
        # Initialize client with the API key
        client = OpenAI(api_key=api_key)

        # Create a chat completion with the updated API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant specializing in business operations automation."},
                {"role": "user", "content": final_prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"


# Main function
def main():
    st.set_page_config(page_title="Automate Biz OPs", page_icon="📝")
    st.title("📝 Automate Biz OPs — Automate your business operations")
    st.caption("Demo Mode - Learn how to structure better prompts!")

    # Sidebar for API key input
    st.sidebar.header("⚙️ Settings")
    api_key = st.sidebar.text_input("Enter your OpenAI API Key", type="password", help="Your API key is never stored")
    
    if api_key:
        st.sidebar.success("✓ API Key provided")
    else:
        st.sidebar.warning("⚠ API Key required")

    # Main content
    st.subheader("Tell me about your business")
    business = st.text_input("Business Field", value="Jewellery making, handmade products, fashion etc")
    ops = st.text_area(
        "Operations problems", 
        value="Orders on social platform; Lost orders; Payment Tracking cash, bank transfers; Manual follow ups for conversion and Pending payments",
        height=100
    )
    time_spent = st.text_input("Time Spent", value="6hrs per week")
    solutions = st.text_input("Looking for", value="Automated solutions to save operations time by 90%")

    st.subheader("Top 3 challenging tasks and ONE thing you want to fix")
    draft = st.text_area("Challenges:", height=140, placeholder="Describe your main challenges here...")

    if st.button("🔍 Recommend solutions", type="primary"):
        if not api_key:
            st.error("⚠️ Please enter your OpenAI API key in the sidebar to continue.")
        elif not all([business, ops, time_spent, solutions]):
            st.warning("⚠️ Please fill in all required fields before generating.")
        else:
            with st.spinner("🔄 Looking for solutions..."):
                enhanced_prompt = enhance_prompt(api_key, business, ops, time_spent, solutions)

                if enhanced_prompt.startswith("Error:"):
                    st.error(enhanced_prompt)
                else:
                    st.success("✓ Solutions found!")
                    st.subheader("📋 Recommended Solutions:")
                    st.markdown(enhanced_prompt)
                    
                    # Add download button
                    st.download_button(
                        label="📥 Download Recommendations",
                        data=enhanced_prompt,
                        file_name="business_automation_recommendations.txt",
                        mime="text/plain"
                    )

    st.divider()
    st.info("💡 This is demo mode showing business problems and available solutions. The AI generates customized recommendations based on your input!")


if __name__ == "__main__":
    main()