from langgraph.graph import StateGraph
from langgraphagenticai.state.state import State
from langgraph.graph import START,END
from langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode
from src.langgraphagenticai.nodes.web_search_node import WebSearchNode


class GraphBuilder:
    def __init__(self,model,checkpointer=None,tavily_api_key: str | None = None):
        self.llm = model
        self.checkpointer = checkpointer
        self.tavily_api_key = tavily_api_key
        self.graph_builder = StateGraph(State)

    def basic_chatbot_build_graph(self):
        """
        Builds a basic chatbot graph using LangGraph.
        This method initializes a chatbot node using the `BasicChatbotNode` class 
        and integrates it into the graph. The chatbot node is set as both the 
        entry and exit point of the graph.
        """

        self.basic_chatbot_node=BasicChatbotNode(self.llm)

        self.graph_builder.add_node("chatbot",self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot",END)

    def setup_graph(self, usecase: str):
        usecase = usecase.lower()

        if usecase == "basic_chatbot":
            self.basic_chatbot_build_graph()
        elif usecase == "web_search_chatbot":
            self.web_search_chatbot_build_graph()
        else:
            raise ValueError("Unknown usecase")

        return self.graph_builder.compile(checkpointer=self.checkpointer)

    
    def web_search_chatbot_build_graph(self):
        if not self.tavily_api_key:
            raise ValueError("tavily_api_key is required for web_search_chatbot usecase")

        web_node = WebSearchNode(self.tavily_api_key)
        chatbot_node = BasicChatbotNode(self.llm)

        self.graph_builder.add_node("web_search", web_node.process)
        self.graph_builder.add_node("chatbot", chatbot_node.process)

        self.graph_builder.add_edge(START, "web_search")
        self.graph_builder.add_edge("web_search", "chatbot")
        self.graph_builder.add_edge("chatbot", END)

