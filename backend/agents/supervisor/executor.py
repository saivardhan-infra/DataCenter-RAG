from langchain_core.messages import HumanMessage

from backend.agents.compliance.agent import compliance_agent
from backend.agents.schedule.agent import schedule_agent
from backend.agents.qa.agent import qa_agent
from backend.agents.commissioning.agent import commissioning_agent


AGENTS = {

    "compliance": compliance_agent,

    "schedule": schedule_agent,

    "qa": qa_agent,

    "commissioning": commissioning_agent,

}



def execute_agent(agent_name: str, question: str):

    agent = AGENTS.get(agent_name)


    if not agent:
        return {
            "answer": "No suitable agent found",
            "agent": "none"
        }


    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content=question
                )
            ]
        }
    )


    messages = result["messages"]


    final_message = messages[-1].content


    return {

        "answer": final_message,

        "agent": agent_name

    }