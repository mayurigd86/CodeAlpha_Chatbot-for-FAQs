import tkinter as tk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faqs={
"what is codealpha":"CodeAlpha is a software company that offers virtual internships.",
"about codealpha":"CodeAlpha is a software company that offers virtual internships.",
"how do i submit my task":"You must submit your tasks using the form in your WhatsApp group.",
"where is the submission link":"You must submit your tasks using the form in your WhatsApp group.",
"what are the perks":"Perks include an offer letter, certificate, and recommendation letter.",
"benefits of internship":"Perks include an offer letter, certificate, and recommendation letter.",
"how many tasks must i complete":"You must complete a minimum of two or three tasks.",
"total tasks required":"You must complete a minimum of two or three tasks.",
"can i get an extension":"All tasks must be submitted within the official time frame.",
"need more time":"All tasks must be submitted within the official time frame.",
"where should i upload my code":"You must upload your code to a public GitHub repository.",
"github link submission":"You must upload your code to a public GitHub repository.",
"what should i post on linkedin":"Post a video explanation of your project with your GitHub link.",
"linkedin video verification":"Post a video explanation of your project with your GitHub link.",
"is the certificate verified":"Yes, the completion certificate is QR-verified.",
"who do i contact for help":"Contact support via WhatsApp or email services@codealpha.tech.",
"support email contact":"Contact support via WhatsApp or email services@codealpha.tech.",
"what happens if i submit one task":"Submitting only one task is considered incomplete.",
"what is the duration":"The virtual internship program runs for one month.",
"is this internship paid":"CodeAlpha virtual internships are unpaid training programs.",
"stipend or salary":"CodeAlpha virtual internships are unpaid training programs.",
"when will i get my certificate":"Certificates are issued a few weeks after the deadline.",
"should my github be public":"Yes, your repository must be public so mentors can check it.",
"can i use any language":"Yes, you can use any programming language for your tasks.",
"what if i make a mistake":"Contact the support team immediately to fix your details."
}

faq_questions=list(faqs.keys())

def get_bot_response(user_query):
    user_query=user_query.lower()
    
    if user_query in ["hello","hi","hey","hello alpha","hi alpha"]:
        return "Hello! How can I help you with your CodeAlpha internship today?"
    if user_query in ["Good morning","gm"]:
        return "Good morning! Hope you have a productive day ahead. How can I assist you?"
    if user_query in ["good afternoon","Good Afternoon","Good afternoon"]:
        return "Good afternoon! How can I help you with your internship tasks today?"
    if user_query in ["exit","Bye","bye","Good Bye","By","by","Exit"]:
        return "Goodbye! Have a great day ahead."
        
    cleaned_questions=[q.lower() for q in faq_questions]
    all_texts=cleaned_questions+[user_query]
    vectorizer=TfidfVectorizer()
    tfidf_matrix=vectorizer.fit_transform(all_texts)
    similarity_scores=cosine_similarity(tfidf_matrix[-1],tfidf_matrix[:-1])[0]
    best_match_index=similarity_scores.argmax()
    highest_score=similarity_scores[best_match_index]
    
    if highest_score>0.2:
        matched_question=faq_questions[best_match_index]
        return faqs[matched_question]
    else:
        return "I am sorry, I do not understand that question. Could you please rephrase it?"

def close_window():
    root.destroy()

def send_message():
    user_text=user_entry.get().strip()
    if not user_text:
        return
    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END,"You: "+user_text+"\n","user_style")
    user_entry.delete(0,tk.END)
    response=get_bot_response(user_text)
    chat_box.insert(tk.END,"Alpha: "+response+"\n\n","bot_style")
    chat_box.config(state=tk.DISABLED)
    chat_box.see(tk.END)
    
    if user_text.lower()=="exit":
        root.after(1500,close_window)

root=tk.Tk()
root.title("CodeAlpha FAQ Assistant")
root.geometry("450x550")
root.configure(bg="#F3F4F6")
root.resizable(False,False)

header=tk.Label(root,text="Alpha Assistant",bg="#1E3A8A",fg="white",font=("Segoe UI",14,"bold"),pady=10)
header.pack(fill=tk.X)

chat_frame=tk.Frame(root,bg="#F3F4F6")
chat_frame.pack(fill=tk.BOTH,expand=True,padx=10,pady=(10,70))

chat_box=tk.Text(chat_frame,bd=0,bg="white",font=("Segoe UI",11),wrap=tk.WORD,padx=10,pady=10)
chat_box.pack(fill=tk.BOTH,expand=True)
chat_box.tag_config("user_style",foreground="#10B981",font=("Segoe UI",11,"bold"))
chat_box.tag_config("bot_style",foreground="#1F2937")

chat_box.config(state=tk.NORMAL)
chat_box.insert(tk.END,"Alpha: Hello! I am your CodeAlpha FAQ Assistant. How can I help you today?\n\n","bot_style")
chat_box.config(state=tk.DISABLED)

input_frame=tk.Frame(root,bg="#F3F4F6")
input_frame.place(x=10,y=490,width=430,height=50)

user_entry=tk.Entry(input_frame,bd=1,bg="white",font=("Segoe UI",12),relief=tk.SOLID)
user_entry.place(x=0,y=5,width=320,height=40)
user_entry.bind("<Return>",lambda event:send_message())

send_button=tk.Button(input_frame,text="Send",bd=0,bg="#1E3A8A",fg="white",activebackground="#1D4ED8",activeforeground="white",font=("Segoe UI",11,"bold"),command=send_message)
send_button.place(x=330,y=5,width=100,height=40)

root.mainloop()