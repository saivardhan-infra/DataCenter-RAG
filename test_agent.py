from langchain_core.messages import HumanMessage

from backend.workflows.graph import graph

response = graph.invoke(
    {
        "messages": [
            HumanMessage(
                content="How do I fix CrashLoopBackOff?"
            )
        ]
    }
)

print(response["messages"][-1].content)