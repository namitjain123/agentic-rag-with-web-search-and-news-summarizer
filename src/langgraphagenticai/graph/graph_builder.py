from langgraph.graph import StateGraph
from langgraphagenticai.state.state import State
from langgraph.graph import START,END
from langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode

class GraphBuilder:
    def __init__(self,model,checkpointer=None):
        self.llm=model
        self.graph_builder=StateGraph(State)
        self.checkpointer = checkpointer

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
        """
        Sets up the graph for the selected use case.
        """
        if usecase in ["Basic Chatbot", "basic_chatbot"]:
            self.basic_chatbot_build_graph()
        else:
            # fallback: still build basic for now
            self.basic_chatbot_build_graph()

        # ✅ compile with checkpointer for memory (if provided)
        return self.graph_builder.compile(checkpointer=self.checkpointer)
