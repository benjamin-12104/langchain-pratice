import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config import CUSTOMER_SUPPORT_PROMPT, MODEL_NAME, BASE_URL, MAX_TOKENS, TEMPERATURE
from memory import Memory

st.set_page_config(page_title="Janabalaji Shop", page_icon="🛍️", layout="centered")

st.markdown(
    """
    <style>
    #MainMenu, footer, .stDeployButton {visibility: hidden;}
    .block-container {max-width: 720px; padding-top: 3rem;}
    .shop-header {border-bottom: 3px solid #0f766e; padding-bottom: 0.75rem; margin-bottom: 1.25rem;}
    .shop-header h1 {font-size: 1.8rem; padding: 0; margin: 0;}
    .shop-header p {margin: 0.25rem 0 0; opacity: 0.75;}
    </style>
    <div class="shop-header" height="30px">
        <h1>Janabalaji Shop</h1>
        <p>Ask us about our products, services and more.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def get_chain():
    llm = ChatOllama(
        base_url=BASE_URL,
        model=MODEL_NAME,
        num_predict=MAX_TOKENS,
        temperature=TEMPERATURE,
    )
    prompt = ChatPromptTemplate.from_messages(CUSTOMER_SUPPORT_PROMPT)
    return prompt | llm | StrOutputParser()


# Each visitor gets their own memory and chat history
if "memory" not in st.session_state:
    st.session_state.memory = Memory()
    st.session_state.messages = []


def build_question(user_input):
    history = "\n".join(
        f"{'user' if msg.type == 'human' else 'bot'}: {msg.content}"
        for msg in st.session_state.memory.get_history()
    )
    if not history:
        return user_input
    return f"{user_input}\n\nPrevious conversation:\n{history}"


# Clear chat
if st.session_state.messages:
    if st.button("Start new chat"):
        st.session_state.memory = Memory()
        st.session_state.messages = []
        st.rerun()

# Show the conversation so far
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Suggested questions for a new visitor
suggestion = None
if not st.session_state.messages:
    welcome = st.empty()
    with welcome.container():
        st.write("Hello! How can we help you today?")
        for text in [
            "What products do you sell?",
            "What services do you offer?",
            "How can I contact the shop?",
        ]:
            if st.button(text, use_container_width=True):
                suggestion = text

user_input = st.chat_input("Type your question") or suggestion

if user_input:
    if not st.session_state.messages:
        welcome.empty()

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        try:
            question = build_question(user_input)
            answer = st.write_stream(get_chain().stream({"question": question}))
            print(answer)
        except Exception as error:
            print("Chat error:", error)
            st.error("We couldn't get an answer just now. Please try again in a moment.")
        else:
            st.session_state.memory.add_user_message(user_input)
            st.session_state.memory.add_ai_message(answer)
            st.session_state.messages += [
                {"role": "user", "content": user_input},
                {"role": "assistant", "content": answer},
            ]
            st.rerun()