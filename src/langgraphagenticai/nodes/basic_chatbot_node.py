from langchain_core.messages import AIMessage
from langgraphagenticai.state.state import State

class BasicChatbotNode:
    def __init__(self, model):
        self.llm = model

    def process(self, state: State) -> dict:
        # state["messages"] is full history
        ai_msg = self.llm.invoke(state["messages"])
        # return only the NEW message, LangGraph will merge it if you used add_messages
        return {"messages": [ai_msg]}
