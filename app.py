import streamlit as st
from langchain_ollama import OllamaLLM

# Initialize model
llm = OllamaLLM(model="llama3")

st.set_page_config(page_title="BETA 1.0 GPT")

st.title("🤖 MOD GPT 1.0")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {
            "role": "assistant",
            "content": "Hello! How can I help you today?"
        }
    ]

# Display chat history
for msg in st.session_state["messages"]:
    avatar = "🙋" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.write(msg["content"])


# Generate response
def generate_response(prompt):
    response = llm.stream(prompt)

    full_response = ""

    for chunk in response:
        full_response += chunk
        yield chunk

    st.session_state["full_response"] = full_response


# User input
if prompt := st.chat_input("Type your message..."):

    # Show user message
    st.session_state["messages"].append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user", avatar="🙋"):
        st.write(prompt)

    # Generate assistant response
    with st.chat_message("assistant", avatar="🤖"):
        st.write_stream(generate_response(prompt))

    # Save assistant response
    st.session_state["messages"].append(
        {
            "role": "assistant",
            "content": st.session_state["full_response"]
        }
    )