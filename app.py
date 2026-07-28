import streamlit as st

#st.write("Secret length:", len(st.secrets["OPENROUTER_API_KEY"]))
from search_engine import SearchEngine
from explain import explain_book
from evaluation import Evaluation
from ai_agent import ask_ai
search = SearchEngine()
if "evaluation" not in st.session_state:
    st.session_state.evaluation = Evaluation()

evaluation = st.session_state.evaluation
# Page Configuration
st.set_page_config(
    page_title="AI Library Assistant",
    page_icon="📚",
    layout="wide"
)

# Title
st.title("📚 AI Library Assistant")

# Description
st.write("Welcome to the AI Library Assistant.")
st.write("Search books by Name, Author or ask AI.")

# Input Box
user_input = st.text_input("Ask your question:")

# Button
if st.button("Search"):

    if user_input.strip() == "":
        st.warning("Please enter your question.")

    else:

        books = search.search_by_name(user_input)

        if len(books) > 0:
            evaluation.success()

        else:
            evaluation.failure()


        answer = ask_ai(user_input)

        st.subheader("🤖 AI Response")

        st.info(answer)

st.sidebar.title("📊 Evaluation Report")

report = evaluation.report()

st.sidebar.write(f"🔍 Total Searches: {report['Total Searches']}")
st.sidebar.write(f"✅ Successful: {report['Successful Searches']}")
st.sidebar.write(f"❌ Failed: {report['Failed Searches']}")
st.sidebar.write(f"🎯 Accuracy: {report['Accuracy']}%")