# Generative AI Prompt Templates

## Prompt 1: MCQ Question Generation

**Task:** Generate multiple-choice questions from a given fact.

### Before Prompt
Create a question from this fact.

### After Prompt
You are an expert MCQ question generator.

Create exactly one multiple-choice question from the given fact.

Rules:
1. Provide exactly four unique options.
2. Only one option must be correct.
3. Include the correct answer.
4. Give a simple one-line explanation.
5. Maintain the requested difficulty level.
6. Do not add information that is not supported by the fact.

Return the result in JSON format with these fields: question, options, correct_answer, explanation, difficulty.

**Self-assessment score:** 5/5

---

## Prompt 2: Study Material Summarization

**Task:** Summarize study material for easy learning.

### Before Prompt
Summarize this topic.

### After Prompt
Act as an experienced teacher.

Summarize the given study material in simple English for a beginner.

Requirements:
1. Use clear headings.
2. Explain important concepts in simple words.
3. Include key points and definitions.
4. Give one simple example for difficult concepts.
5. Avoid unnecessary information.
6. Keep the summary organized and easy to revise.

**Self-assessment score:** 5/5

---

## Prompt 3: Professional Email Writing

**Task:** Write a professional email.

### Before Prompt
Write an email to apply for an internship.

### After Prompt
Act as a professional email-writing assistant.

Draft a polite and professional internship application email.

Include:
1. A suitable subject line.
2. A short introduction about the applicant.
3. College and course details.
4. Relevant technical skills and interests.
5. A clear reason for applying.
6. A polite closing.

Use simple professional English. Do not invent personal details. Use placeholders for missing information.

**Self-assessment score:** 5/5

---

## Prompt 4: PowerPoint Presentation Outline

**Task:** Create a structured presentation outline.

### Before Prompt
Create PPT slides about Artificial Intelligence.

### After Prompt
Act as an experienced presentation designer.

Create a PowerPoint outline about Artificial Intelligence for a college-level presentation.

Requirements:
1. Create 8 slides.
2. Give each slide a clear title.
3. Include 3–5 concise bullet points per slide.
4. Start with an introduction and end with a conclusion.
5. Include practical applications and examples.
6. Suggest a suitable visual for each slide.
7. Avoid long paragraphs.

**Self-assessment score:** 5/5

---

## Prompt 5: Python Code Explanation and Debugging

**Task:** Explain Python code and identify errors.

### Before Prompt
Explain this Python code and fix errors.

### After Prompt
Act as a beginner-friendly Python programming tutor.

Analyze the given Python code.

Requirements:
1. Explain what the program does.
2. Identify syntax and logical errors.
3. Explain why each error occurs.
4. Provide the corrected code.
5. Explain the corrected code step by step.
6. Show the expected output.
7. Keep the explanation simple for a beginner.

Do not change the program's intended functionality.

**Self-assessment score:** 5/5

---

## Reflection on Prompt Engineering

I learned that a clear and detailed prompt helps Generative AI produce more useful and accurate responses. Adding a role, task, constraints, output format, and examples can improve the quality of AI-generated results.

The scores above are my self-assessment of prompt clarity and completeness, not scores from an external evaluation.
