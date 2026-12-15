# AI-Powered MCQ Quiz Generator

## 1. Project Overview
The AI-Powered MCQ Quiz Generator is a web application that automatically creates multiple-choice questions from a question bank dataset using Artificial Intelligence.

Users can upload a CSV file, select subjects, topics and difficulty levels, generate questions, take quizzes and download the generated questions.

https://aiquizgenerator44110439.streamlit.app/
## 2. Technologies Used
- Python
- Streamlit
- Pandas
- Groq API
- CSV Dataset

## 3. Dataset Description
The project uses `topic_facts.csv`, containing at least 80 factual records.

Dataset columns:
- fact_id
- subject
- topic
- fact
- difficulty

## 4. Main Features
- CSV file upload and validation
- Dataset preview
- Subject, topic and difficulty filters
- AI-based MCQ generation
- Four answer options per question
- Correct answer and explanation
- Quiz mode with score calculation
- Download generated questions as CSV

## 5. AI Workflow
1. User uploads the CSV dataset.
2. Pandas reads and filters the dataset.
3. Selected facts are sent to the Groq API.
4. The AI generates MCQs in JSON format.
5. The application validates the generated questions.
6. Users can preview questions or take the quiz.
7. Generated questions can be downloaded as CSV.

## 6. AI Model
Model used: `openai/gpt-oss-120b`

API provider: Groq

The API key is stored securely using Streamlit secrets and is not included in the source code.

## 7. Testing
The following features were tested:
- CSV upload
- Dataset loading
- Subject and topic filtering
- Difficulty filtering
- AI question generation
- Answer validation
- Quiz score calculation
- CSV download
- Short-fact question generation

## 8. Responsible AI
- Questions are generated based on the selected facts.
- Generated answers are validated before display.
- API keys are kept private.
- Users should review AI-generated questions for accuracy.

## 9. How to Run the Project

Install dependencies:

`pip install -r requirements.txt`

Run the application:

`python -m streamlit run app.py`

## 10. Future Enhancements
- User login system
- Save quiz history
- More question formats
- Improved question quality checks
- Performance analytics

## 11. Project Repository
GitHub: https://github.com/Mahalakshmiravi06/MCQ-Quiz-Generator.git

Live Application: To be added after deployment.
