import streamlit as st
import os
import re
import matplotlib.pyplot as plt
from openai import OpenAI

# Get API key from environment variable

api_key = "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"

if not api_key:
    st.error("OpenAI API key not found. Please set the OPENAI_API_KEY environment variable.")
    st.stop()

# Initialize OpenAI client with API key
client = OpenAI(api_key=api_key)

def generate_response(concept):
    prompt = f"""You are an expert electrical engineer and programmer.
Generate Python code that simulates and visualizes "{concept}".
Also, provide a brief explanation and suggest real-time applications or mini projects related to it.
Return the output in three sections:
1. Explanation:
2. Code:
3. Applications:"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=800,
    )
    return response.choices[0].message.content

def extract_code(text):
    # Extract python code block from GPT response
    code_blocks = re.findall(r"```python(.*?)```", text, re.DOTALL)
    if code_blocks:
        return code_blocks[0].strip()
    else:
        # fallback: extract after 'Code:' label if no code block markdown
        code_start = text.find("Code:")
        if code_start != -1:
            return text[code_start+5:].strip()
    return ""

st.title("⚡ Electrical Engineering AI Assistant")

concept = st.text_input("Enter an Electrical Engineering concept")

if st.button("Generate") and concept.strip():
    with st.spinner("Generating your assistant response..."):
        output = generate_response(concept)
        st.markdown("### Full AI Output:")
        st.text(output)

        code = extract_code(output)
        if code:
            st.markdown("### Extracted Python Code:")
            st.code(code, language="python")

            try:
                # Safely run visualization code with matplotlib support
                local_vars = {}
                exec(code, {"plt": plt}, local_vars)
                st.pyplot()
            except Exception as e:
                st.error(f"Error running the code: {e}")
        else:
            st.warning("No Python code found in the output.")
