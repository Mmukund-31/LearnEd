# # ai.py
# import os
# import json
# import tempfile
# import google.generativeai as genai
# from dotenv import load_dotenv

# # File parsing
# import pdfplumber
# from pptx import Presentation
# from PIL import Image
# import easyocr   # ✅ replacing tesseract

# # Audio/Video
# from moviepy.editor import VideoFileClip
# import speech_recognition as sr
# from gtts import gTTS

# # Load env
# load_dotenv()
# API_KEY = os.getenv("GEMINI_API_KEY")
# if not API_KEY:
#     raise ValueError(
#         "Please set GEMINI_API_KEY in .env or environment variable GEMINI_API_KEY")

# genai.configure(api_key=API_KEY)
# model = genai.GenerativeModel("gemini-1.5-flash")

# # ---------------- Summarization ----------------


# def summarize_text(text: str) -> str:
#     try:
#         prompt = f"""
#         Summarize the following lecture text into 5 concise study bullet points.

#         Text:
#         {text}
#         """
#         response = model.generate_content(prompt)
#         return response.text.strip() if response and response.text else "⚠️ No summary generated."
#     except Exception as e:
#         return f"❌ Error: {e}"

# # ---------------- MCQ Generator ----------------


# def generate_mcqs(summary: str, num_questions: int = 3) -> list:
#     try:
#         prompt = f"""
#         Create {num_questions} multiple-choice questions from the summary below.
#         Format the response strictly as JSON:
#         {{
#             "mcqs": [
#                 {{
#                     "question": "Question text?",
#                     "options": ["A", "B", "C", "D"],
#                     "answer": "B"
#                 }}
#             ]
#         }}

#         Summary:
#         {summary}
#         """
#         response = model.generate_content(prompt)
#         raw_text = response.text.strip()

#         start = raw_text.find("{")
#         end = raw_text.rfind("}") + 1
#         if start == -1 or end == -1:
#             raise ValueError("No valid JSON found in AI response")
#         mcqs_data = json.loads(raw_text[start:end])
#         return mcqs_data.get("mcqs", [])
#     except Exception as e:
#         return [{"question": f"❌ Error generating MCQs: {e}", "options": [], "answer": ""}]

# # ---------------- Flashcard Generator ----------------


# def generate_flashcards(text: str, num_cards: int = 5) -> list:
#     try:
#         prompt = f"""
#         Create {num_cards} flashcards from the following text.
#         Format as JSON list of objects with 'question' and 'answer'.

#         Text:
#         {text}
#         """
#         response = model.generate_content(prompt)
#         raw_text = response.text.strip()

#         start = raw_text.find("[")
#         end = raw_text.rfind("]") + 1
#         if start == -1 or end == -1:
#             raise ValueError("No valid JSON found in AI response")
#         return json.loads(raw_text[start:end])
#     except Exception as e:
#         return [{"question": f"❌ Error generating flashcards: {e}", "answer": ""}]

# # ---------------- Translation ----------------


# def translate_text(text: str, target_lang: str = "Hindi") -> str:
#     try:
#         prompt = f"""
#         Translate the following text into {target_lang}.
#         Keep meaning intact, use simple and natural student-friendly language.

#         Text:
#         {text}
#         """
#         response = model.generate_content(prompt)
#         return response.text.strip() if response and response.text else "⚠️ No translation generated."
#     except Exception as e:
#         return f"❌ Error: {e}"

# # ---------------- Multi-file Text Extraction ----------------


# def extract_text_from_file(file_path: str, file_type: str) -> str:
#     try:
#         text = ""
#         file_type = file_type.lower()
#         if file_type == "txt":
#             with open(file_path, "r", encoding="utf-8") as f:
#                 text = f.read()
#         elif file_type == "pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 text = "\n".join(page.extract_text()
#                                  or "" for page in pdf.pages)
#         elif file_type in ["pptx", "ppt"]:
#             prs = Presentation(file_path)
#             for slide in prs.slides:
#                 for shape in slide.shapes:
#                     if hasattr(shape, "text"):
#                         text += shape.text + "\n"
#         elif file_type in ["png", "jpg", "jpeg"]:
#             text = extract_text_from_image(file_path)   # ✅ switched to EasyOCR
#         elif file_type in ["mp4", "mov", "avi"]:
#             text = extract_text_from_video(file_path)
#         else:
#             return f"⚠️ Unsupported file type: {file_type}"
#         return text.strip() if text else "⚠️ No text extracted from file."
#     except Exception as e:
#         return f"❌ Error extracting text: {e}"

# # ---------------- Image OCR (EasyOCR) ----------------


# def extract_text_from_image(image_path: str, lang="en") -> str:
#     try:
#         # You can extend: lang='hi', 'te', 'ta', etc. for Indian languages
#         reader = easyocr.Reader([lang], gpu=False)
#         result = reader.readtext(image_path, detail=0)
#         return " ".join(result)
#     except Exception as e:
#         return f"❌ Error extracting text from image: {str(e)}"

# # ---------------- Audio to Text ----------------


# def speech_to_text(audio_file_path: str) -> str:
#     try:
#         recognizer = sr.Recognizer()
#         with sr.AudioFile(audio_file_path) as source:
#             audio = recognizer.record(source)
#         return recognizer.recognize_google(audio)
#     except Exception as e:
#         return f"❌ Error converting audio to text: {e}"

# # ---------------- Video to Text ----------------


# def extract_text_from_video(video_path: str) -> str:
#     try:
#         recognizer = sr.Recognizer()
#         clip = VideoFileClip(video_path)
#         audio_path = tempfile.mktemp(suffix=".wav")
#         clip.audio.write_audiofile(audio_path, codec="pcm_s16le")

#         with sr.AudioFile(audio_path) as source:
#             audio = recognizer.record(source)
#         return recognizer.recognize_google(audio)
#     except Exception as e:
#         return f"❌ Error extracting audio from video: {e}"

# # ---------------- Auto Dub / Voice Translation ----------------


# def auto_dub_video(video_path: str, target_lang: str = "Hindi") -> str:
#     try:
#         transcript = extract_text_from_video(video_path)
#         translated_text = translate_text(transcript, target_lang)

#         # Convert to speech
#         lang_map = {
#             "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
#             "Kannada": "kn", "Malayalam": "ml", "Marathi": "mr",
#             "English": "en"
#         }
#         tts_lang = lang_map.get(target_lang, "hi")
#         tts = gTTS(translated_text, lang=tts_lang)
#         dubbed_audio_path = tempfile.mktemp(suffix=".mp3")
#         tts.save(dubbed_audio_path)

#         return dubbed_audio_path
#     except Exception as e:
#         return f"❌ Error in auto dubbing: {e}"
## functional code ##


# ai.py
import os
import json
import tempfile
from dotenv import load_dotenv
import google.generativeai as genai

# File parsing
import pdfplumber
from pptx import Presentation
from PIL import Image
import easyocr   # ✅ replacing tesseract

# Audio/Video
from moviepy.editor import VideoFileClip
import speech_recognition as sr
from gtts import gTTS

# Load env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError(
        "Please set GEMINI_API_KEY in .env or environment variable GEMINI_API_KEY")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# ---------------- Summarization ----------------


def summarize_text(text: str) -> str:
    try:
        prompt = f"""
        Summarize the following lecture text into 5 concise study bullet points.

        Text:
        {text}
        """
        response = model.generate_content(prompt)
        return response.text.strip() if response and response.text else "⚠️ No summary generated."
    except Exception as e:
        return f"❌ Error: {e}"

# ---------------- MCQ Generator ----------------


def generate_mcqs(summary: str, num_questions: int = 3) -> list:
    try:
        prompt = f"""
        Create {num_questions} multiple-choice questions from the summary below.
        For each question, include a short 'topic' tag for the concept.
        Format the response strictly as JSON:
        {{
            "mcqs": [
                {{
                    "question": "Question text?",
                    "options": ["A", "B", "C", "D"],
                    "answer": "B",
                    "topic": "topic-name"
                }}
            ]
        }}

        Summary:
        {summary}
        """
        response = model.generate_content(prompt)
        raw_text = response.text.strip()

        start = raw_text.find("{")
        end = raw_text.rfind("}") + 1
        if start == -1 or end == -1:
            raise ValueError("No valid JSON found in AI response")
        mcqs_data = json.loads(raw_text[start:end])
        return mcqs_data.get("mcqs", [])
    except Exception as e:
        return [{"question": f"❌ Error generating MCQs: {e}", "options": [], "answer": "", "topic": ""}]

# ---------------- Flashcard Generator ----------------


def generate_flashcards(text: str, num_cards: int = 5) -> list:
    try:
        prompt = f"""
        Create {num_cards} flashcards from the following text.
        Format as JSON list of objects with 'question' and 'answer'.

        Text:
        {text}
        """
        response = model.generate_content(prompt)
        raw_text = response.text.strip()

        start = raw_text.find("[")
        end = raw_text.rfind("]") + 1
        if start == -1 or end == -1:
            raise ValueError("No valid JSON found in AI response")
        return json.loads(raw_text[start:end])
    except Exception as e:
        return [{"question": f"❌ Error generating flashcards: {e}", "answer": ""}]

# ---------------- Translation ----------------


def translate_text(text: str, target_lang: str = "Hindi") -> str:
    try:
        prompt = f"""
        Translate the following text into {target_lang}.
        Keep meaning intact, use simple and natural student-friendly language.

        Text:
        {text}
        """
        response = model.generate_content(prompt)
        return response.text.strip() if response and response.text else "⚠️ No translation generated."
    except Exception as e:
        return f"❌ Error: {e}"

# ---------------- Multi-file Text Extraction ----------------


def extract_text_from_file(file_path: str, file_type: str) -> str:
    try:
        text = ""
        file_type = file_type.lower()
        if file_type == "txt":
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
        elif file_type == "pdf":
            with pdfplumber.open(file_path) as pdf:
                text = "\n".join(page.extract_text()
                                 or "" for page in pdf.pages)
        elif file_type in ["pptx", "ppt"]:
            prs = Presentation(file_path)
            for slide in prs.slides:
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        text += shape.text + "\n"
        elif file_type in ["png", "jpg", "jpeg"]:
            text = extract_text_from_image(file_path)   # ✅ switched to EasyOCR
        elif file_type in ["mp4", "mov", "avi"]:
            text = extract_text_from_video(file_path)
        else:
            return f"⚠️ Unsupported file type: {file_type}"
        return text.strip() if text else "⚠️ No text extracted from file."
    except Exception as e:
        return f"❌ Error extracting text: {e}"

# ---------------- Image OCR (EasyOCR) ----------------


def extract_text_from_image(image_path: str, lang="en") -> str:
    try:
        # You can extend: lang='hi', 'te', 'ta', etc. for Indian languages
        reader = easyocr.Reader([lang], gpu=False)
        result = reader.readtext(image_path, detail=0)
        return " ".join(result)
    except Exception as e:
        return f"❌ Error extracting text from image: {str(e)}"

# ---------------- Audio to Text ----------------


def speech_to_text(audio_file_path: str) -> str:
    try:
        recognizer = sr.Recognizer()
        with sr.AudioFile(audio_file_path) as source:
            audio = recognizer.record(source)
        return recognizer.recognize_google(audio)
    except Exception as e:
        return f"❌ Error converting audio to text: {e}"

# ---------------- Video to Text ----------------


def extract_text_from_video(video_path: str) -> str:
    try:
        recognizer = sr.Recognizer()
        clip = VideoFileClip(video_path)
        audio_path = tempfile.mktemp(suffix=".wav")
        clip.audio.write_audiofile(audio_path, codec="pcm_s16le")

        with sr.AudioFile(audio_path) as source:
            audio = recognizer.record(source)
        return recognizer.recognize_google(audio)
    except Exception as e:
        return f"❌ Error extracting audio from video: {e}"

# ---------------- Auto Dub / Voice Translation ----------------


def auto_dub_video(video_path: str, target_lang: str = "Hindi") -> str:
    try:
        transcript = extract_text_from_video(video_path)
        translated_text = translate_text(transcript, target_lang)

        # Convert to speech
        lang_map = {
            "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
            "Kannada": "kn", "Malayalam": "ml", "Marathi": "mr",
            "English": "en"
        }
        tts_lang = lang_map.get(target_lang, "hi")
        tts = gTTS(translated_text, lang=tts_lang)
        dubbed_audio_path = tempfile.mktemp(suffix=".mp3")
        tts.save(dubbed_audio_path)

        return dubbed_audio_path
    except Exception as e:
        return f"❌ Error in auto dubbing: {e}"

# ---------------- New: Evaluate Quiz ----------------


def evaluate_quiz(mcqs: list, user_answers: list) -> dict:
    """
    mcqs: list of mcq dicts with keys 'question','options','answer','topic'
    user_answers: list of selected answers (strings) aligned with mcqs
    returns: {"score": int_percent, "weak_points": [topic strings]}
    """
    try:
        correct = 0
        topics_wrong = []
        for i, q in enumerate(mcqs):
            correct_answer = q.get("answer", "")
            user_ans = user_answers[i] if i < len(user_answers) else ""
            if user_ans == correct_answer:
                correct += 1
            else:
                topic = q.get("topic", q.get("question")[:40])
                topics_wrong.append(topic)
        total = max(1, len(mcqs))
        score = int((correct / total) * 100)
        # aggregate unique weak topics (limit to 5)
        weak_points = list(dict.fromkeys([t for t in topics_wrong]))[:5]
        return {"score": score, "weak_points": weak_points}
    except Exception as e:
        return {"score": 0, "weak_points": [f"Error evaluating quiz: {e}"]}

# ---------------- New: Generate Personalized Study Plan ----------------


def generate_study_plan(weak_points: list, student_profile: dict, full_text: str = "") -> str:
    """
    weak_points: list of strings (topics)
    student_profile: dict with keys: name, preferred_lang, study_goal, daily_time
    full_text: optional full lecture text to pull context/examples from
    """
    try:
        name = student_profile.get("name", "Student")
        lang = student_profile.get("preferred_lang", "English")
        goal = student_profile.get("study_goal", "Revision")
        daily = student_profile.get("daily_time", 30)

        prompt = f"""
        You are an empathetic AI tutor. Create a concise personalized 7-day study plan for a student named {name}.
        Student preferences:
        - Preferred language: {lang}
        - Study goal: {goal}
        - Daily study time (minutes): {daily}

        The student's weak topics are: {', '.join(weak_points) if weak_points else 'None (student performed well)'}.

        Use the lecture content below for reference where helpful. Provide:
        1) A daily schedule with recommended activities (reading, flashcards, micro-quizzes, short videos).
        2) For each weak topic include 1-2 focused practice tasks and a recommended micro-analogy or example (India-friendly).
        3) Keep language simple and actionable. Keep it under 400 words.

        Lecture content for reference:
        {full_text[:4000]}
        """
        response = model.generate_content(prompt)
        return response.text.strip() if response and response.text else "⚠️ No study plan generated."
    except Exception as e:
        return f"❌ Error generating study plan: {e}"

# ---------------- New: Explain Concept Simply ----------------


def explain_concept_simple(concept_text: str, student_profile: dict = None, analogy: str = "Everyday life") -> str:
    """
    Provide a simple explanation, optionally using a requested analogy and the student's preferred language.
    """
    try:
        name = student_profile.get(
            "name", "Student") if student_profile else "Student"
        lang = student_profile.get(
            "preferred_lang", "English") if student_profile else "English"

        prompt = f"""
        You are a friendly AI tutor. Explain the following concept in very simple student-friendly language suitable for {name}.
        Use the analogy style: {analogy}.
        Keep explanation short (80-200 words). If the student's preferred language is not English, provide the explanation in {lang}.
        Also include one quick 2-step micro-exercise the student can do to test understanding.

        Concept:
        {concept_text}
        """
        response = model.generate_content(prompt)
        return response.text.strip() if response and response.text else "⚠️ No explanation generated."
    except Exception as e:
        return f"❌ Error generating explanation: {e}"

# ---------------- New: Text to Speech ----------------


def text_to_speech(text: str, lang: str = "English") -> str:
    """
    Generate an mp3 file from text using gTTS and return the file path.
    """
    try:
        lang_map = {
            "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
            "Kannada": "kn", "Malayalam": "ml", "Marathi": "mr",
            "English": "en"
        }
        tts_lang = lang_map.get(lang, "en")
        tts = gTTS(text, lang=tts_lang)
        out_path = tempfile.mktemp(suffix=".mp3")
        tts.save(out_path)
        return out_path
    except Exception as e:
        return f"❌ Error generating audio: {e}"
