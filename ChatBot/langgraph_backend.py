from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

# CONFIG = {'configurable': {'thread_id': 'thread-21'}}

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    message = state['messages']
    response = model.invoke(message)
    return {"messages": response}

checkpoint = InMemorySaver()

graph = StateGraph(ChatState)
print(graph)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpoint)

# response = chatbot.invoke({"messages": [HumanMessage(content="what is capital of the india")]}, config=CONFIG)
# ai_message = response["messages"][-1].content
# print(ai_message)


## stream response
# for message_chunk, metadata in chatbot.stream(
#         {'messages': [HumanMessage(content='What is the recipe to make pasta')]},
#     config= {'configurable': {'thread_id': 'thread-21'}},
#     stream_mode= 'messages'
# ):
#     if message_chunk.content:
#         print(message_chunk.content, end='', flush=True)
