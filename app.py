# app.py

import streamlit as st
import google.generativeai as genai

# --- 1. API and Model Configuration ---

# Configure the Gemini API with the key from st.secrets
# Streamlit automatically loads the .streamlit/secrets.toml file
genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

# Initialize the GenerativeModel with the specific model we want to use
model = genai.GenerativeModel('gemini-pro')

# --- 2. Helper Function ---

def get_gemini_response(prompt):
    """
    Sends the user's prompt to the Gemini API and returns the text response.
    """
    try:
        # The generate_content method sends the prompt to the API
        response = model.generate_content(prompt)
        # We extract the generated text from the response
        return response.text
    except Exception as e:
        # Basic error handling
        return f"An error occurred: {e}"

# --- 3. Streamlit App UI ---

# Set the title and icon for the browser tab
st.set_page_config(page_title="Text Generator", page_icon="🤖")

# Display a main header on the web page
st.header("Gemini Text Generator 🤖")

# Create a text area for the user to input their prompt
# The height parameter makes the box taller.
user_prompt = st.text_area("Enter your prompt and ask Gemini anything:", height=150)

# Create a button labeled "Generate"
submit_button = st.button("Generate Text")


# --- 4. App Logic ---

# This 'if' block runs ONLY when the user clicks the 'submit_button'
if submit_button:
    # Check if the user has entered a prompt
    if user_prompt:
        # Show a "loading" spinner while the API call is in progress
        with st.spinner("Generating response..."):
            # Call our helper function to get the response from Gemini
            response = get_gemini_response(user_prompt)
            
            # Display the response
            st.subheader("Generated Response:")
            st.write(response)
    else:
        # Show a warning if the user clicks the button with no prompt
        st.warning("Please enter a prompt first.")