from langchain_core.messages import AIMessage
from langgraphagenticai.state.state import State
from langchain_core.messages import SystemMessage

class BasicChatbotNode:
    def __init__(self, model):
        self.llm = model

    def process(self, state: State) -> dict:
        # If web_context exists, add it as a system message
        web_context = state.get("web_context")
        messages = state["messages"]
        if web_context:
            messages = [
                SystemMessage(content=f"Use the following web search results to answer.\n\n{web_context}")
            ] + messages

        # state["messages"] is full history
        ai_msg = self.llm.invoke(messages)
        # return only the NEW message, LangGraph will merge it if you used add_messages
        return {"messages": [ai_msg]}
