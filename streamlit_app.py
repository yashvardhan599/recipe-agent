import streamlit as st
from langchain_core.messages import HumanMessage
from agnet_graph.agent import ChefGraph

# -------------------------------------
# INIT
# -------------------------------------
def init_state():
    if "graph" not in st.session_state:
        st.session_state.graph = ChefGraph.build_and_compile()

    if "state" not in st.session_state:
        st.session_state.state = {"messages": []}

    if "history" not in st.session_state:
        st.session_state.history = []


# -------------------------------------
# STREAMLIT UI
# -------------------------------------
def run_streamlit():
    st.set_page_config(page_title="Chef Agent", page_icon="👨‍🍳", layout="wide")

    st.title("👨‍🍳 Chef Agent")
    st.caption("Your personal cooking companion")

    init_state()

    # Render chat messages
    for role, msg in st.session_state.history:
        with st.chat_message(role):
            st.write(msg)

    # ChatGPT-like input box at bottom
    user_input = st.chat_input("Ask the Chef something...")

    if user_input:
        # Display user message
        with st.chat_message("user"):
            st.write(user_input)

        st.session_state.history.append(("user", user_input))
        st.session_state.state["messages"].append(HumanMessage(content=user_input))

        # Run graph
        result = st.session_state.graph.invoke(
            st.session_state.state,
            config={"configurable": {"thread_id": "1"}}
        )
        ai_reply = result["messages"][-1].content

        # Display AI response
        with st.chat_message("assistant"):
            st.write(ai_reply)

        st.session_state.history.append(("assistant", ai_reply))
        st.session_state.state["messages"] = result["messages"]


if __name__ == "__main__":
    run_streamlit()
