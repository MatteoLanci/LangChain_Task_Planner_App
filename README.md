# Task Planner App with LangChain Agent �️🤖

An AI-powered task management application built with LangChain and Streamlit. Chat naturally with an intelligent agent to manage your tasks efficiently.

## ✨ Features

- ✅ **Add tasks** with name, description, estimated time (ETA), and priority levels
- 📋 **List and filter tasks** - view all, pending, or completed tasks
- 📊 **View statistics** - get insights on your task progress and time estimates
- 🎯 **Sort tasks** - automatically organize by priority and ETA
- ✔️ **Mark tasks as completed** - track your progress
- 🗑️ **Delete tasks** - remove tasks you no longer need
- 💬 **Natural language interaction** - talk to the AI agent like a human
- 🧠 **Conversation memory** - the agent remembers your previous interactions

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- An OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd LangChain_personal_edu
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
   - On Windows:
     ```bash
     .venv\Scripts\activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```bash
   touch .env
   ```
   
   Add your OpenAI API key:
   ```
   OPENAI_API_KEY=your-openai-api-key-here
   ```

## 🎮 Running the App

1. **Navigate to the app directory**
   ```bash
   cd <your_path>
   ```

2. **Run the Streamlit app**
   ```bash
   streamlit run task_planner_app.py
   ```

3. **Open your browser**
   
   The app will automatically open at `http://localhost:8501`

## 💬 How to Use the App

The AI agent understands natural language. Simply chat with it to manage your tasks!

### 📝 Example Commands

**Adding Tasks:**
```
"Add a task: buy milk by 8 pm, priority high"
"I need to finish the report by Friday at 3pm, high priority"
"Create a task to call the dentist tomorrow, 0.5 hours, medium priority"
```

**Viewing Tasks:**
```
"Show me my task list"
"Show me my pending tasks"
"What tasks are completed?"
"List all my tasks"
```

**Getting Statistics:**
```
"Show me stats about my tasks"
"How many tasks are high priority?"
"What's the total estimated time for pending tasks?"
"How many time is left to complete all my tasks?"
```

**Organizing Tasks:**
```
"In which order should I do my tasks?"
"Sort my tasks by priority"
"What's the total estimated time for my pending tasks?"
```

**Managing Tasks:**
```
"Mark task 1 as completed"
"Delete task 2"
"Complete task 3"
```

## 🎨 App Interface

The application features:
- **Sidebar** - Real-time task overview with statistics and task list
- **Chat Interface** - Natural conversation with the AI agent
- **Task Cards** - Expandable cards showing detailed task information
- **Clear All Button** - Reset all tasks and start fresh

## 📦 Technologies Used

- **LangChain** - AI agent framework with tool calling capabilities
- **LangChain OpenAI** - OpenAI GPT integration
- **Streamlit** - Interactive web application framework
- **Python-dotenv** - Environment variable management

See `requirements.txt` for all dependencies.

## 🔑 Environment Variables

The app requires your OpenAI API key to function. Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your-openai-api-key-here
```

**⚠️ Important:** 
- Never commit your `.env` file to version control
- Keep your API key secure and private
- Make sure you have credits in your OpenAI account

## 🛠️ Troubleshooting

### "Module not found" errors
Ensure your virtual environment is activated and dependencies are installed:
```bash
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

### API Key errors
- Verify the `.env` file exists in the root directory
- Check that `OPENAI_API_KEY` is spelled correctly
- Ensure your API key is valid and has credits available
- Restart the Streamlit app after modifying `.env`

### Streamlit not opening automatically
Manually open the URL displayed in the terminal:
```
http://localhost:8501
```

### Tasks not being added
- Check the chat for error messages
- Verify you're providing all required information (name, description, ETA, priority)
- Make sure your API key is working
- Look at the terminal for debug information

### App is slow or unresponsive
- Check your internet connection
- Verify OpenAI API status
- Restart the Streamlit app: press `Ctrl+C` in terminal and run again

## 🔧 How It Works

The app uses:
1. **LangChain Agents** - AI that can decide which tools to use
2. **Tool Calling** - The agent has access to 7 specialized tools for task management
3. **Function Binding** - OpenAI's function calling API binds tools to the LLM
4. **Session State** - Streamlit maintains task data across interactions
5. **Conversation Memory** - Previous messages are remembered for context

## 📋 Available Tools

The AI agent has access to these tools:
- `add_task` - Creates a new task
- `task_list` - Shows tasks (all/pending/completed)
- `calculate_total_eta` - Calculates time estimates
- `sort_by_priority` - Organizes tasks optimally
- `mark_task_completed` - Marks a task as done
- `show_stats` - Displays task statistics
- `delete_task` - Removes a task

## 🤝 Contributing

Suggestions and improvements are welcome! Feel free to:
- Open issues for bugs or feature requests
- Submit pull requests
- Share your experience using the app

## 📄 License

This project is for educational purposes. Feel free to use and modify it for learning!

## 🙏 Acknowledgments

- **LangChain** - For the powerful agent framework
- **OpenAI** - For GPT models and function calling API
- **Streamlit** - For the excellent web framework

---

**Enjoy managing your tasks with AI! 🚀**

For questions or issues, please open an issue in the repository.
