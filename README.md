# AI Candidate Behavioral Analysis API

An AI-powered system that analyzes candidate interview responses and generates behavioral insights such as **confidence, clarity, sentiment, and technical depth**.

This project demonstrates how Natural Language Processing (NLP) techniques can be applied to evaluate candidate responses during interviews and generate structured feedback useful for recruiters or hiring platforms.

---

## 🚀 Features

* Analyze interview answers using NLP techniques
* Detect **Sentiment** (Positive / Neutral / Negative)
* Evaluate **Confidence Level**
* Measure **Response Clarity**
* Identify **Technical Depth**
* Generate **Candidate Score**
* Generate **Interview Readiness Score**
* Provide **Strengths, Weaknesses, and Suggestions**

---

## 🧠 Example Analysis Output

```json
{
  "analysis": {
    "Candidate Score": 7.5,
    "Interview Readiness Score": 8.5,
    "Sentiment": "Positive",
    "Clarity": "Medium",
    "Confidence": "High",
    "Technical Depth": "High",
    "Strengths": [
      "Demonstrates strong understanding of technical concepts.",
      "Candidate communicates ideas with confidence."
    ],
    "Weaknesses": [
      "Response could include more real-world examples."
    ],
    "Suggestions": [
      "Add practical implementation details when explaining solutions."
    ]
  }
}
```

---

## 🛠 Tech Stack

**Backend**

* Python
* FastAPI
* Uvicorn

**Natural Language Processing**

* Text-based behavioral analysis
* Rule-based NLP evaluation

**Output**

<img width="1920" height="1080" alt="Screenshot (13)" src="https://github.com/user-attachments/assets/9bf96a68-f790-4978-a594-a5fffe5283e6" />
<img width="1920" height="1080" alt="Screenshot (14)" src="https://github.com/user-attachments/assets/57a3256c-e39b-4323-b98d-90bdbd50701e" />
<img width="1920" height="1080" alt="Screenshot (17)" src="https://github.com/user-attachments/assets/12b6070a-aece-4797-a760-de0a8c0259b3" />


---

## 📂 Project Structure

```
candidate-behavior-analysis
│
├── main.py            # FastAPI application
├── analyzer.py        # Behavioral analysis logic
├── sample.txt         # Example interview response
├── requirements.txt   # Project dependencies
├── README.md          # Project documentation
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/candidate-behavior-analysis.git
cd candidate-behavior-analysis
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the API

Start the FastAPI server

```bash
uvicorn main:app --reload
```

Server will
