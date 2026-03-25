# AI Interview Coach

AI Interview Coach is a web-based application that simulates an interview environment. It allows users to practice answering questions and receive structured feedback on their responses.

---

## Overview

This project is designed to help users improve their interview skills by providing a simple and interactive interface. It generates interview questions based on selected topics and evaluates user responses with feedback and scoring.

---

## Features

- Generates interview questions for selected subjects
- Accepts user responses through an input interface
- Evaluates answers and provides structured feedback
- Displays score, strengths, mistakes, and improved answers
- Lightweight and easy to use

---

## Technologies Used

- Python
- Streamlit

---

## Project Structure

ai-interview-coach/
    app.py
    requirements.txt
    README.md

---

## Installation

1. Clone the repository

git clone https://github.com/your-username/ai-interview-coach.git

2. Navigate to the project directory

cd ai-interview-coach

3. Install dependencies

pip install -r requirements.txt

---

## Running the Application

Run the following command to start the application:

python -m streamlit run app.py

The application will open in your default web browser.

---

## How It Works

1. Select a subject such as Java, DBMS, or HR
2. Click on "Start Interview" to generate a question
3. Enter your answer in the input field
4. Click "Evaluate" to receive feedback

The system provides:
- A score out of 10
- Strengths of the answer
- Areas of improvement
- A suggested improved answer

---

## Design Approach

This project uses a simulated evaluation mechanism to mimic AI-based feedback. The architecture is designed in a way that it can be easily extended to integrate with real AI APIs such as OpenAI or Google Gemini.

---

## Future Enhancements

- Integration with real AI APIs
- Support for additional subjects
- Difficulty level selection
- Progress tracking and analytics
- Voice-based interaction

---

## Author

Usha Sri