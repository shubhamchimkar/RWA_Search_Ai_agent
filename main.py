from dotenv import load_dotenv
from typing import Annotated, List
from langgraph.graph import StateGraph, StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

load_dotenv()

llm = init_chat_model("gpt-4o")

class State(TypedDict):  #State flowing through the graph populating one by one nodes we havein langgraph
    messages: Annotated[list, add_messages]
    user_question: str | None
    google_results: str | None
    bing_results: str | None
    reddit_results: str | None
    selected_reddit_urls: list[str] | None
    reddit_post_data: str | None
    google_analysis: str | None
    bing_analysis: str | None
    reddit_analysis: str | None
    final_analysis: str | None

# Define the graph

def google_search(state: State):
    user_question = state.get("user_question", "")
    print(f"Searching Google for:{user_question}")

    google_results = []
    return {"google_results": google_results}


def bing_search(state: State):
    user_question = state.get("user_question", "")
    print(f"Searching Bing for:{user_question}")

    bing_results = []
    return {"bing results" : bing_results}


def reddit_search(state: State):
    user_question = state.get("user_question", "")
    print(f"Searching Reddit for:{user_question}")

    reddit_results = []
    return {"reddit results" : reddit_results}

def analyze_reddit_posts(state: State):
    return {"selected_reddit_urls": []}


def retrive_reddit_posts(state: State):
    return {"reddit_post_data": []}

def analyze_google_results(state: State):
    return {"google_analysis": ""}


def analyze_bing_results(state: State):
    return {"bing_analysis": ""}


def analyze_reddit_results(state: State):
    return {"reddit_analysis": ""}


def synthesize_analysis(state: State):
    return {"final_answer": ""}


# Build the graph
graph_builder = StateGraph(State)

# Add nodes to the graph
graph_builder.add_node("google_search", google_search)
graph_builder.add_node("bing_search", bing_search)
graph_builder.add_node("reddit_search", reddit_search)
graph_builder.add_node("analyze_google_results", analyze_google_results)
graph_builder.add_node("analyze_bing_results", analyze_bing_results)
graph_builder.add_node("analyze_reddit_results", analyze_reddit_results)
graph_builder.add_node("analyze_reddit_posts", analyze_reddit_posts)
graph_builder.add_node("retrive_reddit_posts", retrive_reddit_posts)
graph_builder.add_node("synthesize_analysis", synthesize_analysis)

# Define edges between nodes running parallel searches
graph_builder.add_edge(START, end_key="google_search")
graph_builder.add_edge(START, end_key="bing_search")
graph_builder.add_edge(START, end_key="reddit_search")

# Define edges for analyzing search results
graph_builder.add_edge(start_key="google_search", end_key="analyze_reddit_posts")
graph_builder.add_edge(start_key="bing_search", end_key="analyze_reddit_posts")
graph_builder.add_edge(start_key="reddit_search", end_key="analyze_reddit_posts")
graph_builder.add_edge(start_key="analyze_reddit_posts", end_key="retrive_reddit_posts")

# Define edges for final synthesis
graph_builder.add_edge(start_key="retrive_reddit_posts", end_key="analyze_google_results")
graph_builder.add_edge(start_key="retrive_reddit_posts", end_key="analyze_bing_results")
graph_builder.add_edge(start_key="retrive_reddit_posts", end_key="analyze_reddit_results")

graph_builder.add_edge(start_key="analyze_google_results", end_key="synthesize_analysis")
graph_builder.add_edge(start_key="analyze_bing_results", end_key="synthesize_analysis")
graph_builder.add_edge(start_key="analyze_reddit_results", end_key="synthesize_analysis")

graph_builder.add_edge(start_key="synthesize_analysis", end_key=END)

# Compile the graph
state_graph = graph_builder.compile()

# Create the graph instance
def run_chatbot():
    print("Multi-Source Research Agent")
    print("Type 'exit to quit\n'")

    while True:
        # Get user input
        user_input = input("Ask me anything: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        # Run the graph
        state ={
            "messages": [{"role": "user", "content": user_input}],
            "user_question": user_input,
            "google_results": None,
            "bing_results": None,
            "reddit_results": None,
            "selected_reddit_urls": None,
            "reddit_post_data": None,
            "google_analysis": None,
            "bing_analysis": None,
            "reddit_analysis": None,
            "final_answer": None,
        }

        print("\n Starting parallel research porcess...\n")
        print("Launching Google, Bing, and Reddit searches...\n")
        final_state = state_graph.invoke(state)

        # Display the final answer
        if final_state.get("final_answer"):
            print(f"\nFinal Answer:\n{final_state.get('final_answer')}\n")
                                    
        print("-"*80)


if __name__ == "__main__":
    run_chatbot()


