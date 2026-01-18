import uuid
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.memory import MemorySaver

from langgraphagenticai.LLMS.groq_llm import get_groq_llm
from langgraphagenticai.graph.graph_builder import GraphBuilder

# Keep ONE checkpointer instance so memory persists while server runs
checkpointer = MemorySaver()

def run_usecase_graph(provider: str, model: str, api_key: str, usecase: str, thread_id: str | None, message: str,tavily_api_key=None):  
    
    tid = thread_id or str(uuid.uuid4())
    # 2) Create the LLM (Groq)
    if provider.lower() != "groq":
        raise ValueError("Only groq is supported right now")

    llm = get_groq_llm(model=model, api_key=api_key)

      # 3) Build graph
    gb = GraphBuilder(model=llm, checkpointer=checkpointer, tavily_api_key=tavily_api_key)
    app = gb.setup_graph(usecase)
    # 4) initial state: put user's message into messages
    input_state = {"messages": [HumanMessage(content=message)]}

    # 5) invoke graph with config containing thread_id
    output_state = app.invoke(
        input_state, config={"configurable": {"thread_id": tid}})

    # 6) last message should be AI
    assistant_text = output_state["messages"][-1].content

    return tid, assistant_text
