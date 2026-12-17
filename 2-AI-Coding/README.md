# AI Coding – Code Generation and Debugging

## 1. Objective

The objective of this activity is to understand how Generative AI can help write Python code, identify bugs, and suggest corrections.

## 2. AI Prompt Used

Act as an experienced Python programmer. Review the following Python code, identify any logical errors, explain why they occur, and provide corrected code with a simple explanation.

## 3. Initial Code (Before Fix)

```python
correct_answer = "Python"

user_answer = input("Enter your answer: ")

if user_answer == correct_answer:
    print("Correct answer!")
else:
    print("Wrong answer!")
```

## 4. Bug Identified

The initial program compares the user's answer directly with the correct answer.

For example:
- Correct answer: Python
- User enters: python

The program displays "Wrong answer!" because Python treats uppercase and lowercase letters as different characters.

## 5. Corrected Code (After Fix)

```python
correct_answer = "Python"

user_answer = input("Enter your answer: ")

if user_answer.strip().lower() == correct_answer.lower():
    print("Correct answer!")
else:
    print("Wrong answer!")
```

## 6. Explanation of the Fix

- `strip()` removes unnecessary spaces at the beginning and end of the input.
- `lower()` converts the text into lowercase.
- The comparison now works regardless of uppercase or lowercase letters.

## 7. Testing and Expected Output

**Test Case 1:**

```text
Enter your answer: python
Correct answer!
```

**Test Case 2:**

```text
Enter your answer: Java
Wrong answer!
```

The corrected program was executed successfully with both test inputs.

## 8. Learning Outcome

Through this activity, I learned how Generative AI can assist with Python debugging and code improvement. I understood how to identify a logical error, correct it, and make a program more user-friendly.
