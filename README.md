# 🎓 Campus Placement Assistant Agent

## 📌 Project Description

The **Campus Placement Assistant Agent** is an AI-powered chatbot designed to help students with campus placement-related information and guidance.

The system allows students to ask questions about placement rules, company recruitment drives, eligibility criteria, and resume ranking.

It uses Google's Gemini AI model to understand student queries and provide relevant responses. The application also stores previous chat conversations so students can refer to their chat history.

This project aims to make the campus placement process easier, faster, and more accessible for students.

## 🎯 Project Objectives

- Provide placement-related information to students.
- Help students understand company eligibility criteria.
- Check student eligibility based on branch, CGPA, and backlogs.
- Provide information about upcoming company drives.
- Rank resumes based on company-required skills.
- Maintain previous chat history.
- Reduce confusion during campus placement preparation.

## ✨ Key Features

### 1. AI Chatbot
Students can interact with an AI chatbot and ask placement-related questions.

### 2. Placement Rules
Provides information about campus placement rules and regulations.

### 3. Eligibility Checking
Checks student eligibility based on:
- Department / Branch
- CGPA
- Number of backlogs

### 4. Company Drive Information
Displays company recruitment information, including:
- Company name
- Job role
- Minimum CGPA
- Eligible branches
- Maximum allowed backlogs
- Drive date
- Required skills

### 5. Resume Ranking
Ranks candidates based on the skills mentioned in their resumes and the selected company's required skills.

### 6. Chat History
Stores previous conversations in a JSON file.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML5 | Frontend structure |
| CSS3 | Website styling |
| JavaScript | Chatbot interaction |
| Google Gemini AI | AI-powered responses |
| JSON | Chat history storage |
| VS Code | Development environment |

## 📂 Project Structure

```text
Campus-Placement-Assistant-Agent/
│
└── placement-agent/
    │
    ├── index.html
    │
    ├── app.py
    │
    ├── config.py
    │
    ├── chat_history.json
    │
    ├── README.md
    │
    └── .venv/
```

### File Description

- **index.html** – Provides the chatbot user interface using HTML, CSS, and JavaScript.
- **app.py** – Main Python application that handles chatbot requests, AI integration, eligibility checking, and resume ranking.
- **config.py** – Contains application settings, placement rules, and company drive details.
- **chat_history.json** – Stores previous student and chatbot conversations.
- **README.md** – Contains project documentation.
- **.venv/** – Python virtual environment containing project dependencies.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd placement-agent
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install flask google-genai
```

### Step 6: Configure Gemini API Key

Set your Gemini API key as an environment variable.

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

### Step 7: Run the Application

```bash
python app.py
```

### Step 8: Open in Browser

```text
http://127.0.0.1:5000
```

## 💡 Example Student Queries

1. What are the campus placement rules?
2. Which companies are available for placement?
3. I have 8.1 CGPA and zero backlogs. Am I eligible?
4. What skills are required for a Software Engineer role?
5. Rank these resumes for a company drive.

## 🔮 Future Enhancements

- Upload resumes directly in PDF format.
- Add student login and registration.
- Provide interview preparation questions.
- Add aptitude and technical mock tests.
- Create a student placement dashboard.
- Add placement statistics and reports.
- Improve resume ranking using advanced AI techniques.

## 🎓 Benefits

- Saves students' time.
- Provides quick placement information.
- Makes eligibility checking easier.
- Helps students understand required job skills.
- Supports better placement preparation.

## 🏁 Conclusion

The Campus Placement Assistant Agent is an AI-based solution that simplifies the campus placement process. It helps students access placement information, check their eligibility, understand company requirements, and compare resumes.

The project demonstrates how Artificial Intelligence can be used to improve student support and campus recruitment management.

**Smart Preparation. Better Opportunities. Successful Placements! 🚀**

## 👨‍💻 Author

**Name:** [Srushti Parshi]

**Course:** Bachelor of Computer Applications (BCA)

**Project Title:** Campus Placement Assistant Agent
