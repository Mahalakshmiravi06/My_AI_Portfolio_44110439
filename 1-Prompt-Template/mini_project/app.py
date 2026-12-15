
import streamlit as st
import pandas as pd
import json
import csv
from io import StringIO
from groq import Groq

st.set_page_config(
    page_title="AI MCQ Quiz Generator",
    page_icon="📝",
    layout="wide"
)

st.title("📝 AI-Powered MCQ Quiz Generator")
st.write("Generate multiple-choice questions using AI.")

# --------------------------------
# GENERATE MCQ
# --------------------------------

def generate_mcq(fact, difficulty):

    api_key = st.secrets.get("GROQ_API_KEY", "")

    if not api_key:
        raise ValueError("Groq API key is missing.")

    client = Groq(api_key=api_key)

    prompt = f"""
Create exactly one MCQ using this fact.

Fact: {fact}
Difficulty: {difficulty}

Return JSON containing:
question, options, correct_answer, explanation, difficulty.

Rules:
- Exactly four unique options.
- Exactly one correct answer.
- Correct answer must match one option.
- Explanation must be one line.
- Do not add unsupported information.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )

    result = json.loads(response.choices[0].message.content)

    options = result.get("options", [])

    if not isinstance(options, list) or len(options) != 4:
        raise ValueError("AI did not return four options.")

    if len(set(options)) != 4:
        raise ValueError("AI returned duplicate options.")

    if result.get("correct_answer") not in options:
        raise ValueError("Correct answer does not match an option.")

    return result


# --------------------------------
# UPLOAD AND READ CSV
# --------------------------------

st.header("Step 1: Upload Your Question Bank")

uploaded_file = st.file_uploader(
    "Choose your CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        content = uploaded_file.getvalue().decode("utf-8-sig")

        # Detect comma, semicolon or tab separator
        try:
            dialect = csv.Sniffer().sniff(
                content[:5000],
                delimiters=",;\t"
            )
            separator = dialect.delimiter
        except csv.Error:
            separator = ","

        df = pd.read_csv(
            StringIO(content),
            sep=separator,
            skipinitialspace=True
        )

        # Clean column headings
        df.columns = [
            str(column).strip().lower().replace("\ufeff", "")
            for column in df.columns
        ]

        st.write("CSV headings detected:", df.columns.tolist())

        required_columns = [
            "fact_id",
            "subject",
            "topic",
            "fact",
            "difficulty"
        ]

        missing_columns = [
            column for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            st.error(
                f"Missing columns: {missing_columns}. "
                "Please check your CSV headings and separator."
            )
            st.stop()

        df = df[required_columns].dropna()

        if df.empty:
            st.error("Your CSV contains no valid facts.")
            st.stop()

        st.success("CSV uploaded successfully!")

        st.subheader("Question Bank Preview")
        st.dataframe(df, use_container_width=True)

        st.write("**Total facts:**", len(df))

        # --------------------------------
        # FILTERS
        # --------------------------------

        st.header("Step 2: Filter Your Questions")

        subject_options = ["All"] + sorted(
            df["subject"].astype(str).unique().tolist()
        )

        subject = st.selectbox(
            "Select Subject",
            subject_options
        )

        filtered_df = df.copy()

        if subject != "All":
            filtered_df = filtered_df[
                filtered_df["subject"] == subject
            ]

        topic_options = ["All"] + sorted(
            filtered_df["topic"].astype(str).unique().tolist()
        )

        topic = st.selectbox(
            "Select Topic",
            topic_options
        )

        if topic != "All":
            filtered_df = filtered_df[
                filtered_df["topic"] == topic
            ]

        difficulty = st.selectbox(
            "Select Difficulty",
            ["All", "Easy", "Medium", "Hard"]
        )

        if difficulty != "All":
            filtered_df = filtered_df[
                filtered_df["difficulty"].astype(str).str.lower()
                == difficulty.lower()
            ]

        st.write("Filtered facts:", len(filtered_df))

        # --------------------------------
        # GENERATE QUESTIONS
        # --------------------------------

        st.header("Step 3: Generate MCQs Using AI")

        if not filtered_df.empty:

            number = st.number_input(
                "Number of questions",
                min_value=1,
                max_value=len(filtered_df),
                value=min(5, len(filtered_df))
            )

            if st.button("Generate MCQs"):

                generated = []
                rejected = 0

                selected = filtered_df.head(int(number))

                progress = st.progress(0)

                for i, (_, row) in enumerate(selected.iterrows()):

                    try:
                        question = generate_mcq(
                            row["fact"],
                            row["difficulty"]
                        )

                        question["subject"] = row["subject"]
                        question["topic"] = row["topic"]
                        question["fact_id"] = row["fact_id"]

                        generated.append(question)

                    except Exception as error:
                        rejected += 1
                        st.warning(
                            f"Fact {row['fact_id']} rejected: {error}"
                        )

                    progress.progress((i + 1) / len(selected))

                st.session_state["questions"] = generated
                st.session_state["rejected"] = rejected
                st.session_state["submitted"] = False

                st.success(
                    f"{len(generated)} questions generated successfully!"
                )

                st.write("Rejected questions:", rejected)

        else:
            st.warning("No facts match your selected filters.")

        # --------------------------------
        # DISPLAY QUESTIONS
        # --------------------------------

        questions = st.session_state.get("questions", [])

        if questions:

            st.header("Step 4: Your Generated Quiz")

            for i, q in enumerate(questions):

                st.subheader(f"Question {i + 1}")
                st.write(q["question"])

                for option in q["options"]:
                    st.write("- " + option)

                with st.expander("Reveal Answer"):
                    st.write("Correct answer:", q["correct_answer"])
                    st.write("Explanation:", q["explanation"])

            # --------------------------------
            # TAKE QUIZ
            # --------------------------------

            st.header("Step 5: Take Your Quiz")

            answers = []

            for i, q in enumerate(questions):

                answer = st.radio(
                    f"Question {i + 1}: {q['question']}",
                    q["options"],
                    key=f"quiz_answer_{i}"
                )

                answers.append(answer)

            if st.button("Submit Quiz"):

                score = sum(
                    answers[i] == q["correct_answer"]
                    for i, q in enumerate(questions)
                )

                st.session_state["score"] = score
                st.session_state["answers"] = answers
                st.session_state["submitted"] = True

            if st.session_state.get("submitted", False):

                score = st.session_state["score"]
                percentage = score / len(questions) * 100

                st.subheader("Your Quiz Result")

                st.metric(
                    "Score",
                    f"{score} / {len(questions)}"
                )

                st.metric(
                    "Percentage",
                    f"{percentage:.2f}%"
                )

                for i, q in enumerate(questions):

                    st.write(f"Question {i + 1}")

                    if st.session_state["answers"][i] == q["correct_answer"]:
                        st.success("Correct!")
                    else:
                        st.error("Incorrect!")

                    st.write("Correct answer:", q["correct_answer"])
                    st.write("Explanation:", q["explanation"])

            # --------------------------------
            # DOWNLOAD CSV
            # --------------------------------

            st.header("Step 6: Download Questions")

            export_data = []

            for q in questions:

                export_data.append({
                    "question": q["question"],
                    "option_1": q["options"][0],
                    "option_2": q["options"][1],
                    "option_3": q["options"][2],
                    "option_4": q["options"][3],
                    "correct_answer": q["correct_answer"],
                    "explanation": q["explanation"],
                    "difficulty": q["difficulty"],
                    "subject": q["subject"],
                    "topic": q["topic"]
                })

            export_df = pd.DataFrame(export_data)

            st.download_button(
                "Download Questions as CSV",
                export_df.to_csv(index=False),
                "generated_mcqs.csv",
                "text/csv"
            )

    except Exception as error:
        st.error(f"Error: {error}")

else:
    st.info("Please upload your CSV file to get started.")
