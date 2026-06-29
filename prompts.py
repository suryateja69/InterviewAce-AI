def create_questions_prompt(candidate: dict) -> str:
    skills = ", ".join(candidate["skills"])

    return f"""
You are a professional interviewer.

Create exactly {candidate["question_count"]} interview questions.

Candidate Details:
Name: {candidate["name"]}
Status: {candidate["status"]}
Experience: {candidate["experience"]}
Career Goal: {candidate["career_goal"]}
Skills: {skills}
Interview Type: {candidate["interview_type"]}
Difficulty: {candidate["difficulty"]}

Rules:
- Ask questions from the selected skills.
- If interview type is Mixed, include technical, HR, and problem-solving questions.
- Keep questions clear.
- Do not include answers.
- Do not include explanations.
- Number each question.

Output only the numbered questions.
"""


def create_evaluation_prompt(candidate: dict, answers: list) -> str:
    qa_text = ""

    for index, item in enumerate(answers, start=1):
        qa_text += f"""
Question {index}: {item["question"]}
Answer {index}: {item["answer"]}
"""

    return f"""
You are an expert interview evaluator and career mentor.

Candidate:
Name: {candidate["name"]}
Status: {candidate["status"]}
Experience: {candidate["experience"]}
Career Goal: {candidate["career_goal"]}
Self-rated Skills: {candidate["ratings"]}

Interview Answers:
{qa_text}

Generate a professional Career Insights report.

Use this exact format:

Overall Score: XX/100
Technical Score: XX/100
Communication Score: XX/100
Confidence Score: XX/100

Strengths:
- 
- 
- 

Areas to Improve:
- 
- 
- 

Top 5 Suitable Career Roles:
1. Role Name - Match %
2. Role Name - Match %
3. Role Name - Match %
4. Role Name - Match %
5. Role Name - Match %

Skill Analysis:
- Compare self-rated skills with interview performance.

Learning Roadmap:
- 
- 
- 

Keep it clear, practical, and concise.
"""