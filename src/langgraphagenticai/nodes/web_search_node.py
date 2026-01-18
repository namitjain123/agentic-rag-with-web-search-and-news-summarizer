from src.langgraphagenticai.state.state import State
from langchain_community.tools.tavily_search import TavilySearchResults

class WebSearchNode:
    def __init__(self, tavily_api_key: str, k: int = 5):
        self.tool = TavilySearchResults(tavily_api_key=tavily_api_key, k=k)

    def process(self, state: State) -> dict:
        """
        Takes the user's latest message and searches the web.
        Stores results into state['web_context'].
        """
        # last user question
        user_question = state["messages"][-1].content

        results = self.tool.invoke({"query": user_question})

        # Convert results into a text block that the LLM can use
        # results is typically a list of dicts with title/url/content
        lines = []
        for i, r in enumerate(results, start=1):
            title = r.get("title", "")
            url = r.get("url", "")
            content = r.get("content", "")
            lines.append(f"{i}. {title}\n{url}\n{content}")

        web_context = "\n\n".join(lines) if lines else "No web results found."

        return {"web_context": web_context}
