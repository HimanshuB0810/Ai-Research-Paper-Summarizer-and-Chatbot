This is a professional `README.md` designed to showcase your **Full-Stack AI** skills on GitHub. It highlights both the visual Streamlit application and the conversational logic of the chatbot.

---

# AI Research Navigator & Contextual Chatbot 🔬🤖

A dual-purpose AI repository demonstrating **Full-Stack AI Development** using the Google Gemini 2.5-flash model. This project features a polished Streamlit web application for summarizing complex research papers and a command-line chatbot capable of maintaining conversation history.

## 🚀 Features

### 1. AI Research Navigator (Web App)

* **Dynamic Summarization**: Summarizes classic AI papers (e.g., *Attention Is All You Need*, *BERT*) using Google's Gemini Pro.
* **Tailored Explanations**: Users can choose between Beginner-Friendly, Technical, Code-Oriented, or Mathematical explanation styles.
* **Adjustable Depth**: Selectable explanation lengths (Short, Medium, or Long) via an intuitive slider.
* **Modern UI**: Built with a clean, responsive layout using Streamlit and custom CSS.

### 2. Contextual AI Chatbot (CLI)

* **Persistent Memory**: Uses LangChain's `SystemMessage`, `HumanMessage`, and `AIMessage` to maintain context throughout the conversation.
* **Live Interaction**: A continuous loop for real-time chatting directly from your terminal.

## 🛠️ Tech Stack

* **LLM:** Google Gemini 2.5-flash
* **Framework:** LangChain (Core, Google GenAI)
* **Frontend:** Streamlit
* **Environment:** Python, Dotenv

## 📋 Installation & Setup

1. **Clone the repository:**
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

```


2. **Install dependencies:**
```bash
pip install streamlit langchain-google-genai python-dotenv

```


3. **Configure Environment Variables:**
Create a `.env` file in the root directory and add your Google API Key:
```env
GOOGLE_API_KEY=your_actual_api_key_here

```



## 💻 Usage

### To run the Research Navigator (GUI):

```bash
streamlit run Ai_Research_Paper_Summarizer.py

```

### To run the Contextual Chatbot (CLI):

```bash
python chatbot.py

```

*Type `exit` to end the chat session.*

## 📂 Project Structure

* `Ai_Research_Paper_Summarizer.py`: The Streamlit frontend and summarization logic.
* `chatbot.py`: The terminal-based chatbot with message history management.
* `template.json`: Externalized prompt templates for consistent AI responses.
* `.env`: Secure storage for API credentials.

---

*Developed as part of a Full-Stack AI project.*