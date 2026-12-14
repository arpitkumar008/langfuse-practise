from dotenv import load_dotenv

load_dotenv()  # must run before Langfuse and the model read their keys

from langfuse import get_client, observe, propagate_attributes
from langfuse.langchain import CallbackHandler
from models import model
from tools import calculate_right_refund , get_today_date
from tools import issue_refund_ticket,get_user_purchase_history
from langchain.agents import create_agent
from prompts import agent_system_prompt
from objects import Answer
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage
from uuid import uuid4

langfuse = get_client()
langfuse_handler = CallbackHandler()

agent = create_agent(
    model=model,
    system_prompt=agent_system_prompt,
    tools=[calculate_right_refund,get_user_purchase_history,issue_refund_ticket,get_today_date],
    response_format=Answer,
    checkpointer=InMemorySaver()
)

@observe(name="refund-agent-turn")
def run_turn(text: str, thread_id: str):
    """One user message -> one Langfuse trace. Turns are grouped by session_id."""
    with propagate_attributes(session_id=thread_id, trace_name="refund-agent-turn"):
        response = agent.invoke(
            {"messages": HumanMessage(content=text)},
            config={
                "configurable": {"thread_id": thread_id},
                "callbacks": [langfuse_handler],  # traces LLM calls, tools, graph steps
            },
        )
        return response["structured_response"]


def run_conversation():
    thread_id = str(uuid4())

    text = "I would like to request a refund"
    print(text)

    conversation = True

    try:
        while conversation:
            structured_response = run_turn(text, thread_id)

            print(structured_response.answer)

            conversation = structured_response.conversation

            if conversation:
                text = input("reply: \n")

        print("the job is done!")
    finally:
        langfuse.flush()  # send buffered traces before the script exits


if __name__ == "__main__":
    run_conversation()
