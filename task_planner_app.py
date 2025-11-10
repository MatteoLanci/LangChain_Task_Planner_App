import os

import streamlit as st
from dotenv import load_dotenv
from datetime import datetime

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool
from langchain_core.chat_history import InMemoryChatMessageHistory

load_dotenv()

st.set_page_config(
  page_title="Task Planner App",
  page_icon="🗂️",
  layout="wide",
  initial_sidebar_state="expanded"
)

if 'tasks' not in st.session_state:
    st.session_state.tasks = []

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = InMemoryChatMessageHistory()

if 'messages' not in st.session_state:
    st.session_state.messages = []


def get_tasks():
    """Returns task list in a safe way"""
    if 'tasks' not in st.session_state:
        st.session_state.tasks = []
    return st.session_state.tasks

def add_task_to_state(task):
    """Adds a task to the session state in a safe way"""
    if 'tasks' not in st.session_state:
        st.session_state.tasks = []
    st.session_state.tasks.append(task)

@tool
def add_task(name: str, description: str, eta: float, priority: str) -> str:
    """Adds a task to the task list.

    Args:
      name: short name of the task
      description: detailed description of the task
      eta: estimated time of arrival/completion (float number of hours)
      priority: priority level (low, medium, high)
    """
    
    priority = priority.lower()
    if priority not in ['low', 'medium', 'high']:
        return "Error: Priority must be 'low', 'medium', or 'high'."
    
    tasks = get_tasks()
    task = {
        'id': len(tasks) + 1,
        'name': name,
        'description': description,
        'eta': eta,
        'priority': priority,
        'completed': False,
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    add_task_to_state(task)
    return f"Task '{name}' added successfully."

@tool
def task_list(filter: str = 'all') -> str:
    """Shows task list, optionally filtered by status.
    
    Args:
      filter: 'all', 'completed', or 'pending'
    """

    tasks = get_tasks()

    if not tasks:
        return "No tasks available."
    
    filter = filter.lower()

    if filter == 'pending':
        tasks = [t for t in tasks if not t['completed']]
    elif filter == 'completed':
        tasks = [t for t in tasks if t['completed']]

    if not tasks:
        return f"No tasks found for filter '{filter}'."
    
    result = f"Tasks ({filter}):\n\n"
    for task in tasks:
        status = "✅" if task['completed'] else "⏳"
        result += f"{status} ID {task['id']}: {task['name']}\n"
        result += f" Priority: {task['priority']} | ETA: {task['eta']} hours\n"
        result += f" {task['description']}\n\n"

    return result

@tool
def calculate_total_eta(active_only: bool = True) -> str:
    """Calculates total estimated time for all tasks.
    
    Args:
      active_only: if True, only consider pending tasks
    """
    
    tasks = get_tasks()

    if active_only:
        tasks = [t for t in tasks if not t['completed']]
    
    total_eta = sum(t['eta'] for t in tasks)
    num_tasks = len(tasks)

    task_type = 'pending' if active_only else 'all'
    return f"Total ETA for {num_tasks} {task_type} tasks: {total_eta} hours."

@tool
def sort_by_priority() -> str:
    """Sorts optimally the task list by priority and ETA."""

    tasks = [t for t in get_tasks() if not t['completed']]

    if not tasks:
        return "No pending tasks to sort."

    priority_map = {'high': 3, 'medium': 2, 'low': 1}

    sorted_tasks = sorted(
        tasks,
        key= lambda t: (priority_map[t['priority']], -t['eta']),
        reverse=True
    )

    result = "Tasks sorted by priority and ETA:\n\n"
    for i, task in enumerate(sorted_tasks, 1):
        result += f"{i}. ID {task['id']}: {task['name']} | Priority: {task['priority']} | ETA: {task['eta']} hours\n"
        result += f"  -> {task['description']}\n\n"

    return result

@tool
def mark_task_completed(task_id: int) -> str:
    """Marks a task as completed by its ID.
    
    Args:
      task_id: ID of the task to mark as completed
    """

    task_id = int(task_id)

    for task in get_tasks():
        if task['id'] == task_id:
            if task['completed']:
                return f"Task ID {task_id} is already marked as completed."
            task['completed'] = True
            return f"Task '{task['name']}' marked as completed."
        
    return f"Task with ID {task_id} not found."

@tool
def show_stats() -> str:
    """Shows statistics about tasks."""
    
    tasks = get_tasks()
    if not tasks:
        return "No tasks available. Start adding one!"
    
    totals = len(tasks)
    completed = len([t for t in tasks if t['completed']])
    pending = totals - completed

    total_time = sum(t['eta'] for t in tasks)
    completed_time = sum(t['eta'] for t in tasks if t['completed'])
    pending_time = total_time - completed_time

    high_priority = len([t for t in tasks if t['priority'] == 'high' and not t['completed']])
    medium_priority = len([t for t in tasks if t['priority'] == 'medium' and not t['completed']]) 
    low_priority = len([t for t in tasks if t['priority'] == 'low' and not t['completed']])

    percentage_completed = (completed / totals) * 100 if totals > 0 else 0

    return f"""STATS TASK PLANNER:
            - Total tasks: {totals}
            - Completed tasks: {completed} {percentage_completed:.2f}%
            - Pending tasks: {pending}

            time:
            - Total estimated time: {total_time} hours
            - Completed time: {completed_time} hours
            - Pending time: {pending_time} hours  

            priority:
            - High priority pending: {high_priority}
            - Medium priority pending: {medium_priority}
            - Low priority pending: {low_priority}
          """

@tool
def delete_task(task_id: int) -> str:
    """Deletes a task from the task list by its ID.
    
    Args:
      task_id: ID of the task to delete
    """

    task_id = int(task_id)
    tasks = get_tasks()

    for i, task in enumerate(tasks):
        if task['id'] == task_id:
            name = task['name']
            st.session_state.tasks.pop(i)
            return f"Task '{name}' deleted successfully."
        
    return f"Task with ID {task_id} not found."

#!AGENT
tools=[
        add_task,
        task_list,
        calculate_total_eta,
        sort_by_priority,
        mark_task_completed,
        show_stats,
        delete_task
        ]

def create_task_agent():
    """Creates a LangChain agent with task management tools using OpenAI function calling."""
    
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    llm_with_tools = llm.bind_tools(tools)
    
    return llm_with_tools

#! STREAMLIT INTERFACE
#?title
st.title("🗂️ Task Planner App with LangChain Agent")
st.markdown("*Your AI assistant for managing tasks effectively*")

#?sidebar
with st.sidebar:
    st.header("Your Tasks")

    #?stats
    total = len(st.session_state.tasks)
    completed = len([t for t in st.session_state.tasks if t['completed']])
    pending = total - completed

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Tasks", total)
        st.metric("Pending", pending)
    with col2:
        st.metric("Completed", completed)
        if total > 0:
            percentage_completed = (completed / total) * 100
            st.metric("Completion %", f"{percentage_completed:.0f}%")
    st.divider()

    #?task list
    if st.session_state.tasks:
        for task in st.session_state.tasks:
            with st.expander(
                f"{'✅' if task['completed'] else '⏳'} {task['name']}",
                expanded=False
            ):
                st.write(f"**Description:** {task['description']}")
                st.write(f"**Priority:** {task['priority'].capitalize()}")
                st.write(f"**ETA:** {task['eta']} hours")
                st.write(f"**Status:** {'Completed' if task['completed'] else 'Pending'}")
                st.write(f"**Created at:** {task['created_at']}")
            
    else:
        st.info("No tasks added yet. Use the chat to add your first task!")

    st.divider()

    #?reset button
    if st.button("🗑️ Clear All Tasks", type="secondary"):
        st.session_state.tasks = []
        st.session_state.messages = []
        st.session_state.chat_history = InMemoryChatMessageHistory()
        st.rerun()

#?main area - Chat
st.header("💬 Chat with your Task Planner Agent")

#?show chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#?user input
if prompt := st.chat_input("Ask me to manage your tasks..."):
    #? add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    #?get agent response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                llm_with_tools = create_task_agent()

                #?add user message to chat history for agent
                st.session_state.chat_history.add_user_message(prompt)

                messages = [
                    {"role": "system", "content": """You are a task planning assistant. Help the user manage their tasks effectively using the available tools.
        
                    When the user asks to add a task, use the add_task tool with all required parameters:
                    - name: short task name
                    - description: detailed description
                    - eta: estimated hours (as a number)
                    - priority: must be 'low', 'medium', or 'high'
                    
                    When the user asks to see tasks, use the task_list tool.
                    When the user asks for statistics, use the show_stats tool.
                    Always use the appropriate tool to fulfill requests."""},
                    {"role": "user", "content": prompt}
                ]

                response = llm_with_tools.invoke(messages)
                
                if hasattr(response, 'tool_calls') and response.tool_calls:
                    tool_results = []
                    for tool_call in response.tool_calls:
                        tool_name = tool_call['name']
                        tool_args = tool_call['args']

                        tool_dict = {t.name: t for t in tools}
                        if tool_name in tool_dict:
                            result = tool_dict[tool_name].invoke(tool_args)
                            tool_results.append(f"✅ {result}")
                    
                    output = "\n\n".join(tool_results)
                else:
                    output = response.content if hasattr(response, 'content') else str(response)
                    
                #?add agent response to chat history
                st.session_state.chat_history.add_ai_message(output)

                #?show agent response
                st.markdown(output)

                #?add agent response to session messages
                st.session_state.messages.append({"role": "assistant", "content": output})

                #?reload to show updated sidebar
                st.rerun()

            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Please ensure your OpenAI API key is set correctly in .env file.")
                st.error(f"Debug info: {type(e).__name__}: {str(e)}")
              
#? footer
st.divider()
st.subheader("What to ask ?")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        **Task Manager:**
        - "Add a task ..."
        - "Show me my pending tasks"
        - "Delete task 2"
        """
    )

with col2:
    st.markdown(
        """
        **Organizer:**
        - "In which order should I do my tasks?"
        - "What's the total estimated time for my pending tasks?"
        - "Mark task 3 as completed"
        """
    )

with col3:
    st.markdown(
        """
        **Statistics:**
        - "Show me stats about my tasks"
        - "How many tasks are high priority?"
        - "How many time is left to complete all my tasks?"
        """
    )
