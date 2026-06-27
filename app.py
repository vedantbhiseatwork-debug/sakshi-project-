import streamlit as st
from openai import OpenAI

# 1. Setup the Web Page
st.set_page_config(page_title="AI Fitness Coach", page_icon="🏃")
st.title("🏃 Simple AI Fitness Coach")
st.write("Ask me any health, workout, or diet question!")

# 2. Securely get the API key from Streamlit's settings
api_key = st.secrets.get("OPENAI_API_KEY", "")

# Stop the app if the key is missing
if not api_key:
    st.warning("⚠️ Please add your OPENAI_API_KEY to the Streamlit Secrets settings to use this app.")
    st.stop()

# Initialize the AI
client = OpenAI(api_key=api_key)

# 3. Create the input box and button
user_question = st.text_input("What is your fitness question?")

if st.button("Get Advice"):
    if user_question:
        with st.spinner("Generating your advice..."):
            try:
                # 4. Ask the AI
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a helpful, highly practical fitness and health coach. Give short, direct answers."},
                        {"role": "user", "content": user_question}
                    ]
                )
                
                # 5. Show the result on the screen
                st.success("Here is your advice:")
                st.write(response.choices[0].message.content)
                
            except Exception as e:
                st.error(f"Something went wrong: {e}")
    else:
        st.error("Please type a question first!")
      
