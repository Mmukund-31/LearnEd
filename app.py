# # app.py
# import os
# import tempfile
# import streamlit as st
# import streamlit.components.v1 as components
# from ai import (
#     summarize_text,
#     generate_mcqs,
#     generate_flashcards,
#     translate_text,
#     extract_text_from_file,
#     speech_to_text,
#     extract_text_from_video,
#     auto_dub_video,
#     extract_text_from_image
# )
# from moviepy.editor import VideoFileClip, AudioFileClip

# # ---------------- Streamlit Config ----------------
# st.set_page_config(page_title="LearnEd AI Tutor", layout="wide")
# st.title("📘 LearnEd – AI-Powered Study Assistant")

# # ---------------- Custom CSS for UI ----------------
# st.markdown("""
#     <style>
#         body { background: linear-gradient(135deg, #f5f7fa, #c3cfe2); }
#         .stButton>button {
#             background: linear-gradient(90deg, #4A90E2, #50E3C2);
#             color: white;
#             border-radius: 12px;
#             padding: 10px 24px;
#             font-size: 16px;
#             transition: 0.3s;
#         }
#         .stButton>button:hover {
#             opacity: 0.85;
#             transform: translateY(-2px);
#         }
#         .stProgress>div>div>div>div { background-color: #4A90E2; }
#         .stTextInput>div>input { border-radius: 10px; padding: 10px; }
#     </style>
# """, unsafe_allow_html=True)

# # ---------------- Sidebar ----------------
# st.sidebar.header("⚙️ Options")
# input_mode = st.sidebar.radio("Choose Input Method:", [
#                               "Upload File", "Enter Text Manually"])

# # ---------------- File Upload / Manual Input ----------------
# text_input = ""
# uploaded_file = None

# if input_mode == "Upload File":
#     uploaded_file = st.file_uploader(
#         "Upload your file (txt, pdf, ppt/pptx, jpg/png, mp3/wav, mp4/mov/avi)",
#         type=["txt", "pdf", "ppt", "pptx", "png", "jpg",
#               "jpeg", "mp3", "wav", "mp4", "mov", "avi"]
#     )

#     if uploaded_file:
#         file_type = uploaded_file.name.split(".")[-1].lower()
#         temp_path = os.path.join("temp", uploaded_file.name)
#         os.makedirs("temp", exist_ok=True)
#         with open(temp_path, "wb") as f:
#             f.write(uploaded_file.read())

#         if file_type in ["mp3", "wav"]:
#             st.info("🎙️ Converting audio to text...")
#             text_input = speech_to_text(temp_path)
#         elif file_type in ["mp4", "mov", "avi"]:
#             st.info("🎬 Extracting text from video...")
#             text_input = extract_text_from_video(temp_path)
#         elif file_type in ["png", "jpg", "jpeg"]:
#             st.info("🖼️ Extracting text from image...")
#             ocr_lang = st.sidebar.selectbox(
#                 "Select OCR language for images",
#                 ["English", "Hindi", "Telugu", "Tamil",
#                     "Kannada", "Malayalam", "Marathi"]
#             )
#             lang_map = {"English": "en", "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
#                         "Kannada": "kn", "Malayalam": "ml", "Marathi": "mr"}
#             text_input = extract_text_from_image(
#                 temp_path, lang=lang_map[ocr_lang])
#         else:
#             st.info(f"📂 Extracting text from {file_type.upper()}...")
#             text_input = extract_text_from_file(temp_path, file_type)
# elif input_mode == "Enter Text Manually":
#     text_input = st.text_area("✍️ Enter your lecture notes or content here:")

# if not text_input:
#     st.info("Please upload files or paste lecture text to continue.")
#     st.stop()

# # ---------------- Helper: Confetti ----------------


# def show_confetti():
#     components.html(
#         """
#         <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.5.1/dist/confetti.browser.min.js"></script>
#         <script>
#         confetti({ particleCount: 150, spread: 100 });
#         </script>
#         """,
#         height=0,
#     )


# # ---------------- Tabs ----------------
# tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
#     ["📂 Input / Upload", "📌 Summary", "📝 Quiz",
#         "🎴 Flashcards", "🌍 Translation", "🎬 Video Dubbing"]
# )

# # ---------------- Tab 1: Input ----------------
# with tab1:
#     st.subheader("📄 Extracted / Input Text")
#     st.write(text_input)

# # ---------------- Tab 2: Summary ----------------
# with tab2:
#     if st.button("🔍 Summarize"):
#         summary = summarize_text(text_input)
#         st.subheader("📌 Summary")
#         st.write(summary)
#         st.download_button("⬇️ Download Summary", summary,
#                            file_name="summary.txt")

# # ---------------- Tab 3: Quiz ----------------
# with tab3:
#     st.subheader("📝 Quiz Questions")
#     summary = summarize_text(text_input)
#     mcqs = generate_mcqs(summary)
#     for i, mcq in enumerate(mcqs, 1):
#         st.markdown(f"**Q{i}. {mcq['question']}**")
#         user_answer = st.radio(f"Select answer:", mcq["options"], key=f"q{i}")
#         if st.button(f"Submit Q{i}"):
#             if user_answer == mcq["answer"]:
#                 st.success("✅ Correct!")
#                 show_confetti()
#             else:
#                 st.error(f"❌ Wrong! Correct Answer: {mcq['answer']}")

# # ---------------- Tab 4: Flashcards ----------------
# with tab4:
#     st.subheader("🎴 Flashcards")
#     flashcards = generate_flashcards(text_input)
#     for idx, card in enumerate(flashcards):
#         card_html = f"""
#         <div class="flashcard-container" id="flashcard-{idx}">
#             <div class="flashcard">
#                 <div class="front">{card['question']}</div>
#                 <div class="back">{card['answer']}</div>
#             </div>
#         </div>
#         <style>
#         .flashcard-container {{ perspective: 1000px; display:inline-block; margin:10px; }}
#         .flashcard {{ width:250px; height:150px; text-align:center; transition: transform 0.8s; transform-style: preserve-3d; cursor:pointer; }}
#         .flashcard .front, .flashcard .back {{ position:absolute; width:100%; height:100%; backface-visibility:hidden; display:flex; align-items:center; justify-content:center; border-radius:12px; padding:10px; font-size:16px; color:white; }}
#         .flashcard .front {{ background: linear-gradient(135deg, #4A90E2, #50E3C2); }}
#         .flashcard .back {{ background: linear-gradient(135deg, #F39C12, #E74C3C); transform: rotateY(180deg); }}
#         </style>
#         <script>
#         const card = document.getElementById("flashcard-{idx}").firstElementChild;
#         card.addEventListener("click", function() {{
#             card.style.transform = card.style.transform === "rotateY(180deg)" ? "rotateY(0deg)" : "rotateY(180deg)";
#         }});
#         </script>
#         """
#         components.html(card_html, height=180)

# # ---------------- Tab 5: Translation ----------------
# with tab5:
#     st.subheader("🌍 Translate Content")
#     target_lang = st.selectbox("Translate To:", [
#                                "Hindi", "Telugu", "Tamil", "Kannada", "Malayalam", "Marathi"])
#     if st.button("🌐 Translate"):
#         translation = translate_text(text_input, target_lang)
#         st.subheader(f"🌍 Translation in {target_lang}")
#         st.write(translation)
#         st.download_button(
#             f"⬇️ Download Translation ({target_lang})", translation, file_name=f"translation_{target_lang}.txt")

# # ---------------- Tab 6: Video Dubbing (Full Merge) ----------------
# with tab6:
#     if uploaded_file and uploaded_file.name.split(".")[-1].lower() in ["mp4", "mov", "avi"]:
#         st.subheader("🎬 Video Dubbing & Merge")
#         dub_lang = st.selectbox("Dub Video To:", [
#                                 "Hindi", "Telugu", "Tamil", "Kannada", "Malayalam", "Marathi"])
#         if st.button("🎙️ Generate Dubbed Video"):
#             with st.spinner("Generating dubbed audio and merging with video..."):
#                 dubbed_audio_path = auto_dub_video(temp_path, dub_lang)
#                 if not os.path.exists(dubbed_audio_path):
#                     st.error("❌ Dubbing failed.")
#                 else:
#                     # Merge audio into video
#                     try:
#                         video_clip = VideoFileClip(temp_path)
#                         audio_clip = AudioFileClip(dubbed_audio_path)
#                         final_clip = video_clip.set_audio(audio_clip)
#                         merged_video_path = tempfile.mktemp(suffix=".mp4")
#                         final_clip.write_videofile(
#                             merged_video_path, codec="libx264", audio_codec="aac", verbose=False, logger=None)
#                         st.success("✅ Dubbed Video Ready!")
#                         st.video(merged_video_path)
#                         with open(merged_video_path, "rb") as f:
#                             st.download_button(
#                                 "⬇️ Download Dubbed Video", f, file_name=f"dubbed_video_{dub_lang}.mp4", mime="video/mp4")
#                     except Exception as e:
#                         st.error(f"❌ Error merging dubbed audio: {e}")

# # ---------------- Sidebar: Progress ----------------
# st.sidebar.header("📊 Progress Tracker")
# st.sidebar.progress(0.6)
# st.sidebar.metric("Doubts Solved", 12)
# st.sidebar.metric("Flashcards Reviewed", 20)
# st.sidebar.metric("Quiz Accuracy", "85%")
# st.sidebar.markdown("🏅 Quiz Champ | 📘 Flashcard Master | 🔥 5-Day Streak")
## functional code ##

# app.py
import os
import tempfile
import json
import streamlit as st
import streamlit.components.v1 as components
from ai import (
    summarize_text,
    generate_mcqs,
    generate_flashcards,
    translate_text,
    extract_text_from_file,
    speech_to_text,
    extract_text_from_video,
    auto_dub_video,
    extract_text_from_image,
    evaluate_quiz,
    generate_study_plan,
    explain_concept_simple,
    text_to_speech
)
from moviepy.editor import VideoFileClip, AudioFileClip

# ---------------- Streamlit Config ----------------
st.set_page_config(page_title="LearnEd AI Tutor", layout="wide")
st.title("📘 LearnEd – AI-Powered Study Assistant & Tutor")

# ---------------- Custom CSS for UI ----------------
st.markdown("""
    <style>
        body { background: linear-gradient(135deg, #f5f7fa, #c3cfe2); }
        .stButton>button {
            background: linear-gradient(90deg, #4A90E2, #50E3C2);
            color: white;
            border-radius: 12px;
            padding: 10px 24px;
            font-size: 16px;
            transition: 0.3s;
        }
        .stButton>button:hover {
            opacity: 0.85;
            transform: translateY(-2px);
        }
        .stProgress>div>div>div>div { background-color: #4A90E2; }
        .stTextInput>div>input { border-radius: 10px; padding: 10px; }
        .profile-card { background: rgba(255,255,255,0.6); padding:12px; border-radius:10px; box-shadow:0 2px 6px rgba(0,0,0,0.05); }
    </style>
""", unsafe_allow_html=True)

# ---------------- Sidebar ----------------
st.sidebar.header("⚙️ Options")
input_mode = st.sidebar.radio("Choose Input Method:", [
                              "Upload File", "Enter Text Manually"])

# ---------------- File Upload / Manual Input ----------------
text_input = ""
uploaded_file = None
temp_path = None

if input_mode == "Upload File":
    uploaded_file = st.file_uploader(
        "Upload your file (txt, pdf, ppt/pptx, jpg/png, mp3/wav, mp4/mov/avi)",
        type=["txt", "pdf", "ppt", "pptx", "png", "jpg",
              "jpeg", "mp3", "wav", "mp4", "mov", "avi"]
    )

    if uploaded_file:
        file_type = uploaded_file.name.split(".")[-1].lower()
        temp_dir = os.path.join("temp")
        os.makedirs(temp_dir, exist_ok=True)
        temp_path = os.path.join(temp_dir, uploaded_file.name)
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.read())

        if file_type in ["mp3", "wav"]:
            st.info("🎙️ Converting audio to text...")
            text_input = speech_to_text(temp_path)
        elif file_type in ["mp4", "mov", "avi"]:
            st.info("🎬 Extracting text from video...")
            text_input = extract_text_from_video(temp_path)
        elif file_type in ["png", "jpg", "jpeg"]:
            st.info("🖼️ Extracting text from image...")
            ocr_lang = st.sidebar.selectbox(
                "Select OCR language for images",
                ["English", "Hindi", "Telugu", "Tamil",
                    "Kannada", "Malayalam", "Marathi"]
            )
            lang_map = {"English": "en", "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
                        "Kannada": "kn", "Malayalam": "ml", "Marathi": "mr"}
            text_input = extract_text_from_image(
                temp_path, lang=lang_map[ocr_lang])
        else:
            st.info(f"📂 Extracting text from {file_type.upper()}...")
            text_input = extract_text_from_file(temp_path, file_type)
elif input_mode == "Enter Text Manually":
    text_input = st.text_area("✍️ Enter your lecture notes or content here:")

if not text_input:
    st.info("Please upload files or paste lecture text to continue.")
    st.stop()

# ---------------- Helper: Confetti ----------------


def show_confetti():
    components.html(
        """
        <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.5.1/dist/confetti.browser.min.js"></script>
        <script>
        confetti({ particleCount: 150, spread: 100 });
        </script>
        """,
        height=0,
    )


# ---------------- Session state for tutor ----------------
if "student_profile" not in st.session_state:
    st.session_state.student_profile = {}
if "diagnostic_questions" not in st.session_state:
    st.session_state.diagnostic_questions = []
if "diagnostic_user_answers" not in st.session_state:
    st.session_state.diagnostic_user_answers = []
if "progress_history" not in st.session_state:
    # list of dicts {"score":.., "weak":..}
    st.session_state.progress_history = []

# ---------------- Tabs ----------------
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs(
    ["📂 Input / Upload", "📌 Summary", "📝 Quiz",
     "🎴 Flashcards", "🌍 Translation", "🎬 Video Dubbing", "🎯 AI Tutor"]
)

# ---------------- Tab 1: Input ----------------
with tab1:
    st.subheader("📄 Extracted / Input Text")
    st.write(text_input)

# ---------------- Tab 2: Summary ----------------
with tab2:
    if st.button("🔍 Summarize"):
        with st.spinner("Generating summary..."):
            summary = summarize_text(text_input)
        st.subheader("📌 Summary")
        st.write(summary)
        st.download_button("⬇️ Download Summary", summary,
                           file_name="summary.txt")

# ---------------- Tab 3: Quiz ----------------
with tab3:
    st.subheader("📝 Quiz Questions (Quick)")
    summary = summarize_text(text_input)
    mcqs = generate_mcqs(summary)
    # Keep previous behavior but avoid immediate st.button inside loop interfering with flow
    for i, mcq in enumerate(mcqs, 1):
        st.markdown(f"**Q{i}. {mcq.get('question', 'No question')}**")
        user_answer = st.radio(f"Select answer for Q{i}:", mcq.get(
            "options", []), key=f"quick_q{i}")
        if st.button(f"Submit Q{i}", key=f"submit_q{i}"):
            if user_answer == mcq.get("answer"):
                st.success("✅ Correct!")
                show_confetti()
            else:
                st.error(f"❌ Wrong! Correct Answer: {mcq.get('answer')}")

# ---------------- Tab 4: Flashcards ----------------
with tab4:
    st.subheader("🎴 Flashcards")
    flashcards = generate_flashcards(text_input)
    for idx, card in enumerate(flashcards):
        card_html = f"""
        <div class="flashcard-container" id="flashcard-{idx}">
            <div class="flashcard">
                <div class="front">{card.get('question', '')}</div>
                <div class="back">{card.get('answer', '')}</div>
            </div>
        </div>
        <style>
        .flashcard-container {{ perspective: 1000px; display:inline-block; margin:10px; }}
        .flashcard {{ width:250px; height:150px; text-align:center; transition: transform 0.8s; transform-style: preserve-3d; cursor:pointer; }}
        .flashcard .front, .flashcard .back {{ position:absolute; width:100%; height:100%; backface-visibility:hidden; display:flex; align-items:center; justify-content:center; border-radius:12px; padding:10px; font-size:16px; color:white; }}
        .flashcard .front {{ background: linear-gradient(135deg, #4A90E2, #50E3C2); }}
        .flashcard .back {{ background: linear-gradient(135deg, #F39C12, #E74C3C); transform: rotateY(180deg); }}
        </style>
        <script>
        const card = document.getElementById("flashcard-{idx}").firstElementChild;
        card.addEventListener("click", function() {{
            card.style.transform = card.style.transform === "rotateY(180deg)" ? "rotateY(0deg)" : "rotateY(180deg)";
        }});
        </script>
        """
        components.html(card_html, height=180)

# ---------------- Tab 5: Translation ----------------
with tab5:
    st.subheader("🌍 Translate Content")
    target_lang = st.selectbox("Translate To:", [
                               "Hindi", "Telugu", "Tamil", "Kannada", "Malayalam", "Marathi"])
    if st.button("🌐 Translate"):
        with st.spinner("Translating..."):
            translation = translate_text(text_input, target_lang)
        st.subheader(f"🌍 Translation in {target_lang}")
        st.write(translation)
        st.download_button(
            f"⬇️ Download Translation ({target_lang})", translation, file_name=f"translation_{target_lang}.txt")

# ---------------- Tab 6: Video Dubbing (Full Merge) ----------------
with tab6:
    if uploaded_file and uploaded_file.name.split(".")[-1].lower() in ["mp4", "mov", "avi"]:
        st.subheader("🎬 Video Dubbing & Merge")
        dub_lang = st.selectbox("Dub Video To:", [
                                "Hindi", "Telugu", "Tamil", "Kannada", "Malayalam", "Marathi"])
        if st.button("🎙️ Generate Dubbed Video"):
            with st.spinner("Generating dubbed audio and merging with video..."):
                dubbed_audio_path = auto_dub_video(temp_path, dub_lang)
                if not os.path.exists(dubbed_audio_path):
                    st.error("❌ Dubbing failed.")
                else:
                    # Merge audio into video
                    try:
                        video_clip = VideoFileClip(temp_path)
                        audio_clip = AudioFileClip(dubbed_audio_path)
                        final_clip = video_clip.set_audio(audio_clip)
                        merged_video_path = tempfile.mktemp(suffix=".mp4")
                        final_clip.write_videofile(
                            merged_video_path, codec="libx264", audio_codec="aac", verbose=False, logger=None)
                        st.success("✅ Dubbed Video Ready!")
                        st.video(merged_video_path)
                        with open(merged_video_path, "rb") as f:
                            st.download_button(
                                "⬇️ Download Dubbed Video", f, file_name=f"dubbed_video_{dub_lang}.mp4", mime="video/mp4")
                    except Exception as e:
                        st.error(f"❌ Error merging dubbed audio: {e}")
    else:
        st.info("Upload a video file in the Input tab to use dubbing features.")

# ---------------- Tab 7: AI Tutor ----------------
with tab7:
    st.subheader("🎯 AI Tutor — Personalized Study Plan & Explanations")

    # --- Student Profile ---
    st.markdown("### 👤 Student Profile (saved in session)")
    with st.form("profile_form", clear_on_submit=False):
        name = st.text_input(
            "Name", value=st.session_state.student_profile.get("name", "Student"))
        preferred_lang = st.selectbox("Preferred Language", [
                                      "English", "Hindi", "Telugu", "Tamil", "Kannada", "Malayalam", "Marathi"], index=0)
        study_goal = st.selectbox(
            "Goal", ["Exam Prep", "Revision", "Understand Concepts", "Assignment Help"], index=0)
        daily_time = st.slider("Daily study time (mins)",
                               10, 180, value=30, step=5)
        submitted = st.form_submit_button("Save Profile")
        if submitted:
            st.session_state.student_profile = {
                "name": name,
                "preferred_lang": preferred_lang,
                "study_goal": study_goal,
                "daily_time": daily_time
            }
            st.success("✅ Profile saved")

    if st.session_state.student_profile:
        st.markdown(
            f"<div class='profile-card'><strong>Name:</strong> {st.session_state.student_profile['name']} &nbsp;&nbsp; <strong>Lang:</strong> {st.session_state.student_profile['preferred_lang']} &nbsp;&nbsp; <strong>Goal:</strong> {st.session_state.student_profile['study_goal']} &nbsp;&nbsp; <strong>Daily:</strong> {st.session_state.student_profile['daily_time']} mins</div>", unsafe_allow_html=True)

    st.markdown("---")

    # --- Diagnostic Quiz Flow ---
    st.markdown("### 🧪 Diagnostic Quiz (helps the tutor identify weak areas)")
    diag_cols = st.columns([2, 1])
    with diag_cols[0]:
        num_diag_q = st.number_input(
            "Number of diagnostic questions", min_value=3, max_value=10, value=5, step=1)
        if st.button("Generate Diagnostic Quiz"):
            with st.spinner("Generating diagnostic MCQs..."):
                summary = summarize_text(text_input)
                diag_mcqs = generate_mcqs(
                    summary, num_questions=int(num_diag_q))
                st.session_state.diagnostic_questions = diag_mcqs
                st.session_state.diagnostic_user_answers = [
                    ""] * len(diag_mcqs)
                st.success(
                    "Diagnostic quiz generated. Answer the questions below.")
    with diag_cols[1]:
        if st.session_state.diagnostic_questions:
            if st.button("Reset Diagnostic Quiz"):
                st.session_state.diagnostic_questions = []
                st.session_state.diagnostic_user_answers = []

    # Render diagnostic questions
    if st.session_state.diagnostic_questions:
        st.markdown("#### Answer diagnostic questions:")
        for i, q in enumerate(st.session_state.diagnostic_questions, start=1):
            st.markdown(f"**Q{i}. {q.get('question', '')}**")
            # preserve choices
            user_sel = st.radio(f"Choose (Q{i})", q.get("options", []), index=0 if i-1 >= len(st.session_state.diagnostic_user_answers)
                                or st.session_state.diagnostic_user_answers[i-1] == "" else q.get("options", []).index(st.session_state.diagnostic_user_answers[i-1]), key=f"diag_{i}")
            st.session_state.diagnostic_user_answers[i-1] = user_sel

        if st.button("Submit Diagnostic Answers"):
            with st.spinner("Evaluating..."):
                eval_result = evaluate_quiz(
                    st.session_state.diagnostic_questions, st.session_state.diagnostic_user_answers)
                score = eval_result.get("score", 0)
                weak_points = eval_result.get("weak_points", [])
                st.session_state.progress_history.append(
                    {"score": score, "weak_points": weak_points})
                st.success(f"Diagnostic complete — Score: {score}%")
                if score >= 80:
                    st.balloons()
                if weak_points:
                    st.warning(
                        f"Weak areas detected: {', '.join(weak_points)}")
                else:
                    st.info("No clear weak areas detected — great job!")

                # generate study plan
                if st.button("Generate Personalized Study Plan"):
                    with st.spinner("Generating study plan..."):
                        plan = generate_study_plan(
                            weak_points, st.session_state.student_profile, text_input)
                        st.subheader("📋 Personalized Study Plan")
                        st.write(plan)
                        st.download_button(
                            "⬇️ Download Study Plan", plan, file_name="study_plan.txt")

    st.markdown("---")

    # --- Explain Concept Simply ---
    st.markdown("### 💡 Ask the Tutor to Explain Any Concept Simply")
    explain_concept = st.text_area(
        "Paste a sentence or paragraph (concept) you want a simpler explanation for:", "")
    analogy_choice = st.selectbox("Prefer an analogy style:", [
                                  "Everyday life", "Cricket analogy", "Cooking analogy", "Engineering analogy", "Visual explanation"], index=0)
    if st.button("Explain Simply"):
        if explain_concept.strip() == "":
            st.error("Paste some concept text above to explain.")
        else:
            with st.spinner("Generating simple explanation..."):
                explanation = explain_concept_simple(
                    explain_concept, student_profile=st.session_state.student_profile, analogy=analogy_choice)
                st.subheader("🧾 Simple Explanation")
                st.write(explanation)
                # TTS option
                if st.button("🔊 Generate Audio for This Explanation"):
                    with st.spinner("Generating audio..."):
                        audio_path = text_to_speech(
                            explanation, lang=st.session_state.student_profile.get("preferred_lang", "English"))
                        if os.path.exists(audio_path):
                            st.audio(audio_path)
                            with open(audio_path, "rb") as f:
                                st.download_button(
                                    "⬇️ Download Explanation Audio", f, file_name="explanation.mp3", mime="audio/mpeg")
                        else:
                            st.error("❌ Audio generation failed.")

    # --- Progress History ---
    st.markdown("---")
    st.markdown("### 📈 Progress History")
    if st.session_state.progress_history:
        for idx, rec in enumerate(st.session_state.progress_history[::-1], start=1):
            st.markdown(
                f"**Attempt {idx}** — Score: {rec['score']}% — Weak: {', '.join(rec['weak_points']) if rec['weak_points'] else 'None'}")
    else:
        st.info(
            "No progress history yet. Run a diagnostic quiz to begin tracking progress.")

# ---------------- Sidebar: Progress ----------------
st.sidebar.header("📊 Progress Tracker")
st.sidebar.progress(0.6)
st.sidebar.metric("Doubts Solved", 12)
st.sidebar.metric("Flashcards Reviewed", 20)
st.sidebar.metric("Quiz Accuracy", "85%")
st.sidebar.markdown("🏅 Quiz Champ | 📘 Flashcard Master | 🔥 5-Day Streak")
