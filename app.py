import streamlit as st
from datetime import datetime
from gtts import gTTS
import tempfile

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="EduMate AI",
    page_icon="📚",
    layout="wide"
)

# ================= SESSION STATE =================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0

if "quiz_attempted" not in st.session_state:
    st.session_state.quiz_attempted = 0

# ================= DEMO QUESTIONS =================
demo_questions = {
    "Deadlock in Operating System": [
        "Define deadlock",
        "Explain deadlock with an example",
        "What are the necessary conditions for deadlock?",
        "Advantages and disadvantages of deadlock"
    ],
    "Data Structures - Stack": [
        "Define stack data structure",
        "Explain stack operations",
        "Give real-world examples of stack"
    ],
    "Database Management System": [
        "What is normalization?",
        "Explain different normal forms",
        "Advantages of normalization"
    ],
    "Indian Constitution (UPSC)": [
        "Explain fundamental rights",
        "Role of directive principles",
        "Difference between FRs and DPSPs"
    ]
}

# ================= DEMO ANSWERS (ACCURATE) =================
demo_answers = {
    "Deadlock in Operating System": {
        "Define deadlock":
            "Deadlock is a condition in an operating system where a set of processes are blocked because each process is holding a resource and waiting for another resource held by another process.",

        "Explain deadlock with an example":
            "Deadlock occurs when two or more processes wait indefinitely for resources held by each other. For example, Process P1 holds Resource R1 and waits for R2, while Process P2 holds R2 and waits for R1. Since neither can proceed, the system enters a deadlock state.",

        "What are the necessary conditions for deadlock?":
            "The four necessary conditions for deadlock are: Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait.",

        "Advantages and disadvantages of deadlock":
            "Deadlock has no direct advantages. However, understanding deadlock helps in designing better systems. Disadvantages include system unresponsiveness, resource wastage, and reduced system performance."
    },

    "Data Structures - Stack": {
        "Define stack data structure":
            "A stack is a linear data structure that follows the Last In First Out (LIFO) principle, where insertion and deletion occur only at one end called the top.",

        "Explain stack operations":
            "The basic stack operations are push (inserting an element), pop (removing the top element), peek (viewing the top element), and isEmpty (checking if the stack is empty).",

        "Give real-world examples of stack":
            "Real-world examples of stack include undo/redo operations in text editors, function call stacks in programming, and browser back button navigation."
    },

    "Database Management System": {
        "What is normalization?":
            "Normalization is the process of organizing data in a database to reduce redundancy and improve data integrity by dividing tables and establishing relationships between them.",

        "Explain different normal forms":
            "The main normal forms are 1NF (atomic values), 2NF (no partial dependency), 3NF (no transitive dependency), BCNF, 4NF, and 5NF.",

        "Advantages of normalization":
            "Normalization reduces data redundancy, improves data consistency, and makes the database easier to maintain."
    },

    "Indian Constitution (UPSC)": {
        "Explain fundamental rights":
            "Fundamental Rights are basic human rights guaranteed by the Indian Constitution to all citizens, ensuring equality, freedom, and protection against exploitation.",

        "Role of directive principles":
            "Directive Principles of State Policy guide the government in making laws to ensure social and economic justice, though they are not legally enforceable.",

        "Difference between FRs and DPSPs":
            "Fundamental Rights are legally enforceable and justiciable, while Directive Principles are non-justiciable and act as guidelines for governance."
    }
}

# ================= REAL PYQ DATA =================
pyq_data = {
    "Deadlock in Operating System": {
        "Explain deadlock with an example": 
            "Deadlock is a condition in which a set of processes are blocked because each process is holding a resource and waiting for another resource held by another process. "
            "For example, Process P1 holds Resource R1 and waits for R2, while Process P2 holds R2 and waits for R1. Since neither process can proceed, the system enters a deadlock state.",

        "List the necessary conditions for deadlock": 
            "The four necessary conditions for deadlock are: (1) Mutual Exclusion, "
            "(2) Hold and Wait, (3) No Preemption, and (4) Circular Wait.",

        "How can deadlock be prevented?": 
            "Deadlock can be prevented by eliminating at least one of the necessary conditions, "
            "such as allowing resource preemption, avoiding hold and wait, or enforcing a strict resource allocation order."
    }
}

# ================= QUIZ DATA =================
quiz_data = {
    "Deadlock in Operating System": {
        "Which is NOT a necessary condition for deadlock?": {
            "options": ["Mutual Exclusion", "Hold and Wait", "Circular Wait", "Preemption"],
            "answer": "Preemption",
            "justification": "Deadlock requires no preemption. If preemption is allowed, deadlock cannot occur."
        }
    }
}

# ================= SIDEBAR =================
st.sidebar.title("📚 Study Buddy Controls")

exam_type = st.sidebar.selectbox(
    "🎯 Exam Type",
    ["10th / 12th Board", "College Semester", "GATE", "UPSC"]
)

difficulty = st.sidebar.selectbox(
    "📈 Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

mode = st.sidebar.radio(
    "🧠 Study Mode",
    ["Normal Study", "Quick Revision (5 min)", "PYQ Focus"]
)

st.sidebar.markdown("---")
st.sidebar.write(f"📊 Quiz Score: {st.session_state.quiz_score}/{st.session_state.quiz_attempted}")

# ================= HEADER =================
st.title("EduMate AI")
st.caption("An AI-Based Exam-Oriented Learning Assistant")

# ================= USER INPUT =================
if "topic" not in st.session_state:
    st.session_state.topic = "Deadlock in Operating System"

topic = st.text_input("📝 Enter Topic", value=st.session_state.topic)
st.session_state.topic = topic

# ================= PYQ DEMO UI =================
if mode == "PYQ Focus" and topic in pyq_data:
    question = st.selectbox(
        "📚 Select Previous Year Question",
        list(pyq_data[topic].keys())
    )
else:
    if topic in demo_questions:
        question = st.selectbox(
            "💬 Select Demo Question",
            demo_questions[topic]
        )
    else:
        question = st.text_input(
            "💬 Ask your question",
            "Explain deadlock with an example"
        )

# ================= VOICE =================
def speak(text):
    tts = gTTS(text=text, lang="en")
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tts.save(tmp.name)
    return tmp.name

# ================= ANSWER LOGIC =================
def generate_answer(topic, question, exam, level, mode):
    # 🔥 ADD THIS BLOCK AT THE VERY TOP
    if topic in demo_answers and question in demo_answers[topic]:
        response = f"📘 **Topic:** {topic}\n\n"
        response += f"💡 **Question:** {question}\n\n"
        response += f"📝 **Answer:**\n{demo_answers[topic][question]}\n\n"
        response += "✅ This is an exam-oriented accurate answer."
        return response
    
    # PYQ MODE
    if mode == "PYQ Focus" and topic in pyq_data:
        return "📚 **Previous Year Answer:**\n\n" + pyq_data[topic][question]

    # NORMAL MODE
    answer = f"{topic} is an important concept frequently asked in examinations."

    if level == "Beginner":
        answer += "\n\nThis explanation is kept simple for easy understanding."
    elif level == "Advanced":
        answer += "\n\nThis explanation includes deeper conceptual clarity."

    if exam == "GATE":
        answer += "\n\nGATE Tip: Focus on definitions and necessary conditions."
    elif exam == "UPSC":
        answer += "\n\nUPSC Tip: Write analytical answers with examples and conclusion."

    if mode == "Quick Revision (5 min)":
        answer = (
            "🔹 Definition\n"
            "🔹 Key points\n"
            "🔹 One example\n"
            "🔹 Diagram hint"
        )

    return answer

# ================= GENERATE =================
if st.button("🚀 Generate Answer"):
    answer = generate_answer(topic, question, exam_type, difficulty, mode)

    st.session_state.chat_history.append(
        {"time": datetime.now().strftime("%H:%M"), "q": question}
    )

    st.subheader("🤖 Answer")
    st.write(answer)

    # Voice
    st.audio(speak(answer))

    # Download
    st.download_button(
        "📥 Download Notes (TXT)",
        data=answer,
        file_name="PYQ_notes.txt"
    )

# ================= QUIZ =================
st.markdown("---")
st.subheader("🎯 Quick Quiz")

if topic in quiz_data:
    for q, data in quiz_data[topic].items():
        choice = st.radio(q, data["options"])

        if st.button("Submit Quiz"):
            st.session_state.quiz_attempted += 1
            if choice == data["answer"]:
                st.session_state.quiz_score += 1
                st.success("✅ Correct Answer")
            else:
                st.error("❌ Wrong Answer")

            st.info(f"🧾 Explanation: {data['justification']}")

# ================= CHAT HISTORY =================
st.markdown("---")
st.subheader("💬 Chat History")

for c in st.session_state.chat_history[-5:]:
    st.write(f"[{c['time']}] {c['q']}")

# ================= FOOTER =================
st.markdown("---")
st.markdown("<center><b>EduMate AI – Intelligent Study Assistant</b></center>", unsafe_allow_html=True)