from tkinter import *
from tkinter import ttk
from textblob import TextBlob
from googletrans import Translator
import matplotlib.pyplot as plt
import csv

comments = []
labels = []
translator = Translator()

def translate_comment(comment):
    try:
        translation = translator.translate(comment, dest='en')
        return translation.text
    except:
        return comment

def analyze_sentiment():
    comment = entry.get()
    translated_comment = translate_comment(comment)
    blob = TextBlob(translated_comment)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    result_label.config(text=f"Sentiment: {sentiment}")
    labels.append(sentiment)
    comments.append((activity_var.get(), comment, translated_comment, sentiment))
    entry.delete(0, END)
    save_to_csv(activity_var.get(), comment, translated_comment, sentiment)

def save_to_csv(activity, original, translated, sentiment):
    with open('feedback.csv', mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([activity, original, translated, sentiment])

def show_chart():
    positive = labels.count("Positive")
    negative = labels.count("Negative")
    neutral = labels.count("Neutral")

    categories = ['Positive', 'Negative', 'Neutral']
    values = [positive, negative, neutral]

    plt.bar(categories, values, color=['green', 'red', 'gray'])
    plt.title("Sentiment Summary")
    plt.xlabel("Sentiment")
    plt.ylabel("Count")
    plt.show()

def show_table():
    table_window = Toplevel(window)
    table_window.title("All Feedback")
    table = ttk.Treeview(table_window, columns=("Activity", "Comment", "Translation", "Sentiment"), show='headings')
    table.heading("Activity", text="Activity")
    table.heading("Comment", text="Comment")
    table.heading("Translation", text="Translation")
    table.heading("Sentiment", text="Sentiment")

    for item in comments:
        table.insert('', END, values=item)

    table.pack(fill='both', expand=True)

window = Tk()
window.title("Sentiment Analyzer")
window.geometry("500x400")

activity_var = StringVar(window)
activity_var.set("Restaurant")

OptionMenu(window, activity_var, "Restaurant", "Supermarket", "Airline", "University").pack(pady=5)

Label(window, text="Enter your comment:").pack()
entry = Entry(window, width=60)
entry.pack()

Button(window, text="Analyze", command=analyze_sentiment).pack(pady=10)
result_label = Label(window, text="")
result_label.pack()

Button(window, text="Show Chart", command=show_chart).pack(pady=5)
Button(window, text="Show Table", command=show_table).pack(pady=5)

window.mainloop()
