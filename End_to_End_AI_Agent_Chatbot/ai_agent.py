import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

# Load environment variables
load_dotenv()

# Get API Keys
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

if not (GROQ_API_KEY and TAVILY_API_KEY and OPENAI_API_KEY):
    raise Exception("Check your .env file for missing API keys.")

# System prompt
SYSTEM_PROMPT = "Act as a smart and friendly AI chatbot"


def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):
    if provider == "Groq":
        llm = ChatGroq(model=llm_id, api_key=GROQ_API_KEY)
    elif provider == "OpenAI":
        llm = ChatOpenAI(model=llm_id, api_key=OPENAI_API_KEY)
    else:
        raise ValueError("Provider must be either 'Groq' or 'OpenAI'")

    # Proper tool setup
    tools = [TavilySearch(api_key=TAVILY_API_KEY, max_results=2)] if allow_search else []

    # Create agent without state_modifier (not supported)
    agent = create_react_agent(
        model=llm,
        tools=tools
    )

    # Build proper state with system and user message(s)
    # If query is a list of str (from your FastAPI endpoint)
    messages = [SystemMessage(content=system_prompt)]
    for msg in query:
        messages.append(HumanMessage(content=msg))

    state = {"messages": messages}

    # Invoke and collect response
    response = agent.invoke(state)
    messages = response.get("messages",[])
    ai_messages = [message.content for message in messages if isinstance(message, AIMessage)]
    return ai_messages[-1] if ai_messages else "No AI response generated."


'''def get_response_from_ai_agent(llm_id, allow_search, provider, query):
    # Choose LLM Provider
    if provider == "Groq":
        llm = ChatGroq(model=llm_id, api_key=GROQ_API_KEY)
    elif provider == "OpenAI":
        llm = ChatOpenAI(model=llm_id, api_key=OPENAI_API_KEY)
    else:
        raise ValueError("Provider must be either 'Groq' or 'OpenAI'")
    
    # Setup tools (Tavily if allowed)
    tools = [TavilySearch(api_key=TAVILY_API_KEY, max_results=2)] if allow_search else []

    # Create the agent
    agent = create_react_agent(model=llm, tools=tools )

    # Chat state
    state = {
        "messages": [
            {"role": "system", "content": "Act as a smart and friendly AI chatbot"},
            {"role": "user", "content": query}
        ]
    }

    # Get AI response
    response = agent.invoke(state)
    messages = response.get("messages", [])
    ai_messages = [msg.content for msg in messages if isinstance(msg, AIMessage)]
    return ai_messages[-1] '''





'''import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage
# Load environment variables
load_dotenv()
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

# Check if keys are loaded
if not (GROQ_API_KEY and TAVILY_API_KEY and OPENAI_API_KEY):
    raise Exception("Check your .env file for missing API keys.")

# Initialize LLMs
openai_llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY)
grog_llm = ChatGroq(model_name="llama-3.3-70b-versatile", api_key=GROQ_API_KEY)



# System prompt
system_prompt = "Act as a smart and friendly AI chatbot"

def get_response_fromai_agent(llm_id,allow_search,system_prompt,provider):
    if provider=="Groq":
        llm=ChatGroq(model=llm_id)
    elif provider=="OpenAI":
        llm=ChatOpenAI(model=llm_id)
        
# Create the agent (update parameter as needed)
# Setup search tool
    tools = [TavilySearch(api_key=TAVILY_API_KEY, max_results=2)] if allow_search else []
    agent = create_react_agent(
        model=llm,
        tools=tools,
        
    )

    query = "Tell me about the apple"
    state = {
        "messages": [
            {"role": "system", "content": "Act as a smart and friendly AI chatbot"},
            {"role": "user", "content": query}
        ]
    }

    response = agent.invoke(state)
    messages=response.get("messages")
    ai_messages = [message.content for message in messages if isinstance(message, AIMessage)]
    return ai_messages[-1]







import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Access API keys using os.environ
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

# Optional: Check if keys are loaded
if not all([GROQ_API_KEY, TAVILY_API_KEY, OPENAI_API_KEY]):
    raise ValueError("One or more API keys are missing in your .env file")

# Setup LLMs and tools
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults

# Initialize LLMs with API keys
openai_llm = ChatOpenAI(model="gpt-4o", api_key=OPENAI_API_KEY)

grog_llm = ChatGroq(model_name="llama3-70b-8192", api_key=GROQ_API_KEY)

# Setup search tool
search_tool = TavilySearchResults(api_key=TAVILY_API_KEY, max_results=2)
'''