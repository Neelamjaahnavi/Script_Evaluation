import streamlit as st
import pandas as pd
from database import init_db, get_connection
from evaluator import evaluate_answer

# Initialize Database
init_db()
conn = get_connection()

st.set_page_config(page_title="AI Student Script Verifier", layout="wide")
st.title("🎓 AI Student Script & Answer Verifier")

# Role Selection
portal = st.sidebar.radio("Select Dashboard Portal:", ["Student Dashboard", "Teacher Dashboard"])

# ==================== STUDENT DASHBOARD ====================
if portal == "Student Dashboard":
    st.header("Student Portal")
    student_name = st.text_input("Enter Your Name or Student ID:")
    
    if student_name.strip():
        # Load Questions
        df_questions = pd.read_sql_query("SELECT * FROM questions", conn)
        
        if df_questions.empty:
            st.info("No questions have been published by the teacher yet.")
        else:
            q_map = {f"Q{row['id']}: {row['question']} (Max Marks: {row['max_score']})": row for _, row in df_questions.iterrows()}
            selected_label = st.selectbox("Select Question / Prompt:", list(q_map.keys()))
            selected_q = q_map[selected_label]
            
            student_ans = st.text_area("Write your script or answer response here:", height=200)
            
            if st.button("Submit for Evaluation"):
                if not student_ans.strip():
                    st.warning("Please provide an answer before submitting.")
                else:
                    with st.spinner("Analyzing semantic similarity with Gemini AI..."):
                        eval_res = evaluate_answer(
                            question=selected_q['question'],
                            reference_answer=selected_q['ref_answer'],
                            student_answer=student_ans,
                            max_marks=selected_q['max_score']
                        )
                        
                        # Save result
                        c = conn.cursor()
                        c.execute('''
                            INSERT INTO submissions (student_name, q_id, student_answer, score, similarity, feedback)
                            VALUES (?, ?, ?, ?, ?, ?)
                        ''', (student_name, selected_q['id'], student_ans, eval_res['score'], eval_res['semantic_similarity_percentage'], eval_res['feedback']))
                        conn.commit()
                        
                        st.success(f"Submission Evaluated! Score: {eval_res['score']} / {selected_q['max_score']}")
                        st.metric(label="Semantic Match", value=f"{eval_res['semantic_similarity_percentage']}%")
                        st.info(f"**AI Evaluation Feedback:** {eval_res['feedback']}")

# ==================== TEACHER DASHBOARD ====================
else:
    st.header("Teacher Portal")
    tab1, tab2, tab3 = st.tabs(["Set New Question", "Student Leaderboard & Scores", "Manual Review & Remarks"])
    
    # TAB 1: Add Question
    with tab1:
        st.subheader("Add Evaluation Question")
        q_text = st.text_area("Question / Script Prompt:")
        ref_ans = st.text_area("Teacher's Reference Answer:")
        max_pts = st.number_input("Maximum Score:", min_value=1, value=10)
        
        if st.button("Publish Question"):
            if q_text and ref_ans:
                c = conn.cursor()
                c.execute("INSERT INTO questions (question, ref_answer, max_score) VALUES (?, ?, ?)", (q_text, ref_ans, max_pts))
                conn.commit()
                st.success("Question published successfully!")
            else:
                st.error("Please fill in both the question and reference answer fields.")

    # TAB 2: Leaderboard
    with tab2:
        st.subheader("Student Rankings & Submissions")
        df_rankings = pd.read_sql_query('''
            SELECT 
                submissions.student_name AS 'Student',
                questions.question AS 'Question',
                submissions.score AS 'Score',
                questions.max_score AS 'Max Score',
                submissions.similarity AS 'Similarity %',
                submissions.feedback AS 'AI Feedback',
                submissions.teacher_review AS 'Teacher Remarks'
            FROM submissions
            JOIN questions ON submissions.q_id = questions.id
            ORDER BY submissions.score DESC
        ''', conn)
        
        if df_rankings.empty:
            st.write("No submissions recorded yet.")
        else:
            st.dataframe(df_rankings, use_container_width=True)

    # TAB 3: Review Submissions
    with tab3:
        st.subheader("Teacher Remarks & Grade Adjustments")
        df_subs = pd.read_sql_query("SELECT id, student_name, student_answer, score, teacher_review FROM submissions", conn)
        
        if df_subs.empty:
            st.write("No submissions available to review.")
        else:
            sub_dict = {f"ID #{row['id']} - Student: {row['student_name']} (Current Score: {row['score']})": row for _, row in df_subs.iterrows()}
            selected_sub_key = st.selectbox("Select Submission:", list(sub_dict.keys()))
            selected_sub = sub_dict[selected_sub_key]
            
            st.write(f"**Submitted Text:**\n>{selected_sub['student_answer']}")
            
            new_remark = st.text_area("Add / Edit Teacher Remarks:", value=selected_sub['teacher_review'])
            if st.button("Update Remarks"):
                c = conn.cursor()
                c.execute("UPDATE submissions SET teacher_review = ? WHERE id = ?", (new_remark, selected_sub['id']))
                conn.commit()
                st.success("Teacher remark saved!")
