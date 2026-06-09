
# CodeAlpha FAQ Assistant (AI Chatbot)

An intelligent, interactive Desktop FAQ Chatbot application built during my virtual internship at CodeAlpha. The chatbot, named **Alpha**, is specifically engineered to answer common queries regarding internship tasks, submission rules, perks, guidelines, and certification processes.

## 🚀 Features

* **Modern Graphical User Interface (GUI):** A clean desktop application built using Python's built-in `tkinter` framework, styled with a modern dark-blue executive layout.
* **Natural Language Processing (NLP Engine):** Powered by Advanced Machine Learning text processing vectors to understand variations of user queries.
* **Smart Typing & Auto-Correction:** Capable of mapping different vocabularies to the correct answer and automatically bypassing minor spelling typos or mistakes.
* **Quick Greetings Integration:** Instant automated friendly responses for standard phrases like *Hi, Hello, Good Morning,* etc.
* **Auto-Exit Handler:** Type *Exit* or *Bye* to prompt a parting message followed by an automatic secure closure of the GUI window.

## 🧠 Technical Architecture & Concept

Unlike static text-matching systems, this chatbot leverages a simplified Natural Language Processing (NLP) framework to handle semantic matching:

1. **TF-IDF Vectorization (`TfidfVectorizer`):** Converts raw conversational strings into multi-dimensional numerical weights based on word importance.
2. **Cosine Similarity (`cosine_similarity`):** Uses geometric vector math to calculate the distance between the user's input and the preset FAQ repository to pick the most accurate answer instantly.

## 🛠️ Built With

* **Python 3.x**
* **Tkinter** (Standard Windows Desktop UI)
* **Scikit-Learn** (Text Vectorization & Machine Learning Mathematics Engine)

## 💻 Installation & Setup

Ensure you have Python installed on your Windows environment, then follow these simple steps to run the project locally:

1. Clone or download this repository.
2. Open your terminal inside the project directory and install the necessary dependencies:
   ```bash
   pip install scikit-learn
