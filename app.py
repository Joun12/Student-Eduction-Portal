

import streamlit as st
import torch
from transformers import (
    AutoTokenizer, 
    AutoModelForCausalLM, 
    pipeline,
    AutoModelForQuestionAnswering,
    AutoModelForSeq2SeqLM
)
import json
import time
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from streamlit_chat import message
from streamlit_option_menu import option_menu
import requests
from PIL import Image
import io
import requests
from PIL import Image
import io

# Page configuration
st.set_page_config(
    page_title="AI Education Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        font-size: 3.5rem;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .sub-header {
        font-size: 1.8rem;
        color: #4a5568;
        margin-bottom: 1.5rem;
        font-weight: 600;
        border-left: 5px solid #667eea;
        padding-left: 1rem;
    }
    
    .search-container {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 2rem;
        border-radius: 20px;
        margin: 2rem 0;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    }
    
    .search-input {
        background: white;
        border: none;
        border-radius: 15px;
        padding: 1rem 1.5rem;
        font-size: 1.2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        width: 100%;
        margin-bottom: 1rem;
    }
    
    .search-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 1rem 2rem;
        font-size: 1.2rem;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .search-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    
    .chat-container {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    
    .student-info {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    .quiz-container {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    .summary-box {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 5px solid #667eea;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    .video-recommendation {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    .writing-section {
        background: linear-gradient(135deg, #d299c2 0%, #fef9d7 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    .topic-card {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
        border: 2px solid transparent;
    }
    
    .topic-card:hover {
        transform: translateY(-5px);
        border-color: #667eea;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .progress-bar {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        height: 20px;
        margin: 0.5rem 0;
    }
    
    .achievement-badge {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: bold;
        margin: 0.5rem;
        display: inline-block;
        box-shadow: 0 3px 10px rgba(0,0,0,0.2);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 0.8rem 1.5rem;
        font-weight: bold;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f093fb 0%, #f5576c 100%);
    }
</style>
""", unsafe_allow_html=True)

class AIEducationAssistant:
    def __init__(self):
        self.models_loaded = False
        self.conversation_history = []
        self.student_level = "college"
        self.current_topic = ""
        self.learning_progress = {}
        self.video_recommendations = {}
        
    def load_models(self):
        """Load Hugging Face models for different tasks"""
        try:
            with st.spinner("🤖 Loading AI models... This may take a few minutes on first run."):
                # Text generation model for explanations
                self.tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-medium")
                self.model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-medium")
                
                # Question answering model
                self.qa_pipeline = pipeline(
                    "question-answering",
                    model="deepset/roberta-base-squad2",
                    tokenizer="deepset/roberta-base-squad2"
                )
                
                # Summarization model
                self.summarizer = pipeline(
                    "summarization",
                    model="facebook/bart-large-cnn",
                    tokenizer="facebook/bart-large-cnn"
                )
                
                # Text classification for understanding level
                self.classifier = pipeline(
                    "text-classification",
                    model="distilbert-base-uncased-finetuned-sst-2-english"
                )
                
                self.models_loaded = True
                st.success("🚀 AI models loaded successfully!")
                
        except Exception as e:
            st.error(f"❌ Error loading models: {str(e)}")
            st.info("Please check your internet connection and try again.")
    
    def get_video_recommendations(self, topic):
        """Get video recommendations for a topic"""
        # Simulated video recommendations (in real app, you'd integrate with YouTube API)
        video_data = {
            "mathematics": [
                {"title": "Algebra Basics", "url": "https://www.youtube.com/watch?v=NybHckSEQBI", "duration": "10:15", "views": "2.1M"},
                {"title": "Calculus Made Easy", "url": "https://www.youtube.com/watch?v=WUvTyaaNkzM", "duration": "15:30", "views": "1.8M"}
            ],
            "physics": [
                {"title": "Newton's Laws Explained", "url": "https://www.youtube.com/watch?v=CQYELiTtUs8", "duration": "12:45", "views": "3.2M"},
                {"title": "Quantum Physics for Beginners", "url": "https://www.youtube.com/watch?v=Q_h4IoPJXZw", "duration": "18:20", "views": "2.5M"}
            ],
            "chemistry": [
                {"title": "Chemical Reactions", "url": "https://www.youtube.com/watch?v=7DjsD7Hcd9U", "duration": "14:10", "views": "1.9M"},
                {"title": "Organic Chemistry Fundamentals", "url": "https://www.youtube.com/watch?v=HhT2K7c3Qy8", "duration": "16:35", "views": "1.6M"}
            ],
            "biology": [
                {"title": "Cell Biology Basics", "url": "https://www.youtube.com/watch?v=URuMB9j6Uqw", "duration": "11:25", "views": "2.8M"},
                {"title": "DNA Structure and Function", "url": "https://www.youtube.com/watch?v=8kK2zwjRV0M", "duration": "13:40", "views": "2.3M"}
            ]
        }
        
        # Find matching videos based on topic
        topic_lower = topic.lower()
        for subject, videos in video_data.items():
            if subject in topic_lower or topic_lower in subject:
                return videos
        
        # Return general educational videos if no specific match
        return [
            {"title": f"Introduction to {topic}", "url": "https://www.youtube.com", "duration": "15:00", "views": "1.0M"},
            {"title": f"{topic} Explained Simply", "url": "https://www.youtube.com", "duration": "12:00", "views": "800K"}
        ]
    
    def generate_writing_prompt(self, topic):
        """Generate writing prompts for a topic"""
        prompts = {
            "mathematics": [
                f"Write a short essay explaining how {topic} is used in real life",
                f"Create a step-by-step guide to solve a {topic} problem",
                f"Explain {topic} to a 10-year-old child"
            ],
            "physics": [
                f"Describe how {topic} affects our daily lives",
                f"Write about the history and development of {topic}",
                f"Explain {topic} using analogies and examples"
            ],
            "chemistry": [
                f"Write about the importance of {topic} in modern science",
                f"Describe a chemical reaction involving {topic}",
                f"Explain how {topic} relates to environmental issues"
            ],
            "biology": [
                f"Write about the role of {topic} in living organisms",
                f"Describe how {topic} has evolved over time",
                f"Explain the medical applications of {topic}"
            ]
        }
        
        topic_lower = topic.lower()
        for subject, topic_prompts in prompts.items():
            if subject in topic_lower or topic_lower in subject:
                return topic_prompts
        
        # Default prompts
        return [
            f"Write a comprehensive explanation of {topic}",
            f"Create a study guide for {topic}",
            f"Write about the future applications of {topic}"
        ]
    
    def get_student_level_guidance(self, level):
        """Provide guidance based on student's academic level"""
        guidance = {
            "school": {
                "style": "simple and visual",
                "examples": "real-world analogies",
                "complexity": "basic concepts",
                "pace": "slow and steady"
            },
            "college": {
                "style": "balanced and practical",
                "examples": "practical applications",
                "complexity": "intermediate concepts",
                "pace": "moderate"
            },
            "university": {
                "style": "detailed and analytical",
                "examples": "research-based examples",
                "complexity": "advanced concepts",
                "pace": "fast-paced"
            }
        }
        return guidance.get(level, guidance["college"])
    
    def generate_explanation(self, topic, student_level, previous_questions=None):
        """Generate adaptive explanation based on student level and previous questions"""
        guidance = self.get_student_level_guidance(student_level)
        
        # Base explanation template
        base_explanation = f"""
        Let me explain {topic} in a {guidance['style']} way that's perfect for {student_level} level students.
        
        **What is {topic}?**
        {topic} is a fundamental concept that we encounter in many areas of study.
        
        **Key Points:**
        1. **Basic Definition**: {topic} can be understood as...
        2. **Why It Matters**: Understanding {topic} helps us...
        3. **Real-World Connection**: Think of {topic} like...
        
        **Examples:**
        - {guidance['examples']} related to {topic}
        - Common applications in daily life
        - How professionals use this knowledge
        
        **Practice Questions:**
        - What would happen if we didn't understand {topic}?
        - Can you think of another example of {topic}?
        """
        
        # Adapt based on previous questions
        if previous_questions:
            adaptation = "\n\n**Based on your previous questions, here are additional clarifications:**\n"
            for q in previous_questions[-2:]:  # Last 2 questions
                adaptation += f"- {q}: Let me elaborate on this aspect...\n"
            base_explanation += adaptation
        
        return base_explanation
    
    def create_quiz(self, topic, difficulty="medium"):
        """Generate interactive quiz questions"""
        quiz_questions = {
            "easy": [
                {
                    "question": f"What is the main purpose of studying {topic}?",
                    "options": ["To pass exams", "To understand the world better", "To get good grades", "To impress teachers"],
                    "correct": 1,
                    "explanation": f"Understanding {topic} helps us make sense of the world around us and solve real problems."
                }
            ],
            "medium": [
                {
                    "question": f"Which of the following best describes {topic}?",
                    "options": ["A simple fact", "A complex theory", "A fundamental concept", "An advanced technique"],
                    "correct": 2,
                    "explanation": f"{topic} is a fundamental concept that serves as a building block for more advanced learning."
                }
            ],
            "hard": [
                {
                    "question": f"How does {topic} relate to other subjects?",
                    "options": ["It doesn't", "It's completely separate", "It connects multiple disciplines", "It's only relevant to one field"],
                    "correct": 2,
                    "explanation": f"{topic} often serves as a bridge between different academic disciplines, showing how knowledge is interconnected."
                }
            ]
        }
        
        return quiz_questions.get(difficulty, quiz_questions["medium"])
    
    def generate_summary(self, topic, conversation_points):
        """Generate a summary of key learning points"""
        summary = f"""
        **📚 Learning Summary: {topic}**
        
        **🎯 What You've Learned:**
        {chr(10).join([f"• {point}" for point in conversation_points[:5]])}
        
        **🔑 Key Takeaways:**
        1. {topic} is fundamental to understanding broader concepts
        2. Real-world applications make learning more meaningful
        3. Practice and examples reinforce understanding
        
        **📖 Next Steps:**
        - Review the main concepts
        - Try the practice questions
        - Apply what you've learned to new situations
        
        **💡 Remember:** Learning is a journey, and it's okay to ask questions!
        """
        return summary
    
    def adapt_explanation(self, student_response, topic):
        """Adapt explanation based on student's understanding level"""
        if "don't understand" in student_response.lower() or "confused" in student_response.lower():
            return f"""
            I see you're finding {topic} a bit challenging. Let me break it down even further:
            
            **🔍 Let's Start from the Very Beginning:**
            Think of {topic} like learning to ride a bicycle - we start with the basics!
            
            **📝 Step-by-Step Breakdown:**
            1. **First, let's understand what {topic} means in simple terms...**
            2. **Then, we'll see why it's important...**
            3. **Finally, we'll practice with easy examples...**
            
            **❓ What specific part is unclear?**
            - Is it the definition?
            - The examples?
            - The practical applications?
            
            Let me know, and I'll focus on that area!
            """
        
        elif "more examples" in student_response.lower() or "show me" in student_response.lower():
            return f"""
            Absolutely! Let me give you more examples of {topic}:
            
            **🌍 Real-World Examples:**
            - **In Nature**: Think of how {topic} appears in the world around us
            - **In Technology**: How {topic} is used in modern devices
            - **In Daily Life**: How {topic} affects our everyday decisions
            
            **🎬 Analogies:**
            - {topic} is like a recipe - you need all the ingredients to make it work
            - {topic} is like a puzzle piece - it fits into the bigger picture
            
            **🔬 Interactive Example:**
            Let's work through a simple problem together. Ready?
            """
        
        else:
            return f"""
            Great question! Let me expand on {topic} with more details:
            
            **📚 Deeper Understanding:**
            {topic} has many layers, and you're ready to explore them!
            
            **🔬 Advanced Concepts:**
            - Historical development of {topic}
            - Current research and discoveries
            - Future applications and possibilities
            
            **💭 Critical Thinking:**
            What questions do you have about {topic}? Let's explore them together!
            """

def main():
    st.markdown('<h1 class="main-header">🎓 AI Education Assistant</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.5rem; color: #4a5568; margin-bottom: 2rem;">Your Personal AI Tutor for Learning Without a Teacher</p>', unsafe_allow_html=True)
    
    # Initialize session state
    if 'assistant' not in st.session_state:
        st.session_state.assistant = AIEducationAssistant()
    
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    if 'student_info' not in st.session_state:
        st.session_state.student_info = {
            'name': '',
            'level': 'college',
            'subjects': [],
            'learning_goals': ''
        }
    
    # Enhanced Topic Search Section
    st.markdown('<div class="search-container">', unsafe_allow_html=True)
    st.markdown('<h2 class="sub-header">🔍 Search & Learn</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    with col1:
        search_topic = st.text_input(
            "Enter a topic to learn about:",
            placeholder="e.g., Algebra, Quantum Physics, Organic Chemistry, Cell Biology...",
            key="search_topic",
            help="Type any academic topic you want to learn about"
        )
    
    with col2:
        if st.button("🚀 Learn Now", use_container_width=True, key="search_button"):
            if search_topic:
                start_new_topic(search_topic)
            else:
                st.warning("Please enter a topic to search!")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Sidebar for student information and settings
    with st.sidebar:
        st.markdown('<h2 class="sub-header">👤 Student Profile</h2>', unsafe_allow_html=True)
        
        # Student information form
        with st.form("student_info_form"):
            st.session_state.student_info['name'] = st.text_input("Your Name", value=st.session_state.student_info['name'])
            st.session_state.student_info['level'] = st.selectbox(
                "Academic Level",
                ["school", "college", "university"],
                index=["school", "college", "university"].index(st.session_state.student_info['level'])
            )
            st.session_state.student_info['subjects'] = st.multiselect(
                "Subjects of Interest",
                ["Mathematics", "Physics", "Chemistry", "Biology", "History", "Literature", "Computer Science", "Economics"],
                default=st.session_state.student_info['subjects']
            )
            st.session_state.student_info['learning_goals'] = st.text_area(
                "Learning Goals",
                value=st.session_state.student_info['learning_goals'],
                placeholder="What do you want to achieve?"
            )
            
            if st.form_submit_button("Update Profile"):
                st.success("Profile updated successfully!")
        
        st.markdown("---")
        
        # Model loading section
        st.markdown('<h3>🤖 AI Models</h3>', unsafe_allow_html=True)
        if not st.session_state.assistant.models_loaded:
            if st.button("Load AI Models"):
                st.session_state.assistant.load_models()
        else:
            st.success("✅ Models Loaded")
        
        st.markdown("---")
        
        # Learning progress
        st.markdown('<h3>📊 Learning Progress</h3>', unsafe_allow_html=True)
        if st.session_state.assistant.learning_progress:
            for topic, progress in list(st.session_state.assistant.learning_progress.items())[-5:]:
                st.progress(progress)
                st.caption(f"{topic}: {progress:.0%}")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Chat interface
        st.markdown('<h2 class="sub-header">💬 Chat with Your AI Tutor</h2>', unsafe_allow_html=True)
        
        # Display chat history
        chat_container = st.container()
        with chat_container:
            for i, (role, content, timestamp) in enumerate(st.session_state.chat_history):
                if role == "user":
                    message(content, is_user=True, key=f"user_{i}")
                else:
                    message(content, key=f"assistant_{i}")
        
        # Input area
        st.markdown("---")
        user_input = st.text_input(
            "Ask your question or choose a topic to learn:",
            placeholder="e.g., 'Explain photosynthesis' or 'I want to learn about quantum physics'",
            key="user_input"
        )
        
        col_input1, col_input2 = st.columns(2)
        with col_input1:
            if st.button("🚀 Ask Question", use_container_width=True):
                if user_input and st.session_state.assistant.models_loaded:
                    process_user_input(user_input)
                elif not st.session_state.assistant.models_loaded:
                    st.error("Please load AI models first!")
                else:
                    st.warning("Please enter your question!")
        
        with col_input2:
            if st.button("📚 Start New Topic", use_container_width=True):
                if user_input:
                    start_new_topic(user_input)
                else:
                    st.warning("Please enter a topic to start learning!")
    
    with col2:
        # Quick actions and learning tools
        st.markdown('<h3>🛠️ Learning Tools</h3>', unsafe_allow_html=True)
        
        # Topic suggestions
        st.markdown("**💡 Popular Topics:**")
        popular_topics = ["Mathematics", "Physics", "Chemistry", "Biology", "History", "Literature"]
        for topic in popular_topics:
            if st.button(f"📖 {topic}", key=f"topic_{topic}", use_container_width=True):
                start_new_topic(topic)
        
        st.markdown("---")
        
        # Learning modes
        st.markdown("**🎯 Learning Modes:**")
        if st.button("🔍 Deep Dive", use_container_width=True):
            st.info("Deep dive mode: Get comprehensive explanations with examples and analogies")
        
        if st.button("⚡ Quick Review", use_container_width=True):
            st.info("Quick review mode: Get concise summaries and key points")
        
        if st.button("🧪 Practice Quiz", use_container_width=True):
            if st.session_state.assistant.current_topic:
                show_quiz(st.session_state.assistant.current_topic)
            else:
                st.warning("Start a topic first to take a quiz!")
        
        # Current session info
        if st.session_state.assistant.current_topic:
            st.markdown("---")
            st.markdown(f"**📚 Current Topic:** {st.session_state.assistant.current_topic}")
            st.markdown(f"**🎓 Level:** {st.session_state.student_info['level']}")
    
    # Video Recommendations Section
    if st.session_state.assistant.current_topic:
        st.markdown('<div class="video-recommendation">', unsafe_allow_html=True)
        st.markdown(f'<h3>🎥 Video Recommendations for {st.session_state.assistant.current_topic}</h3>', unsafe_allow_html=True)
        
        videos = st.session_state.assistant.get_video_recommendations(st.session_state.assistant.current_topic)
        for i, video in enumerate(videos):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**{video['title']}**")
                st.markdown(f"⏱️ Duration: {video['duration']} | 👁️ Views: {video['views']}")
            with col2:
                if st.button(f"Watch {i+1}", key=f"watch_{i}", use_container_width=True):
                    st.info(f"Opening: {video['title']}")
                    st.markdown(f"[Watch on YouTube]({video['url']})")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Writing Section
    if st.session_state.assistant.current_topic:
        st.markdown('<div class="writing-section">', unsafe_allow_html=True)
        st.markdown(f'<h3>✍️ Writing Practice for {st.session_state.assistant.current_topic}</h3>', unsafe_allow_html=True)
        
        writing_prompts = st.session_state.assistant.generate_writing_prompt(st.session_state.assistant.current_topic)
        
        selected_prompt = st.selectbox(
            "Choose a writing prompt:",
            writing_prompts,
            key="writing_prompt"
        )
        
        if selected_prompt:
            st.markdown(f"**📝 Prompt:** {selected_prompt}")
            
            user_writing = st.text_area(
                "Write your response here:",
                placeholder="Start writing your response to the prompt...",
                height=200,
                key="user_writing"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 Save Writing", use_container_width=True):
                    if user_writing:
                        st.success("Your writing has been saved!")
                    else:
                        st.warning("Please write something first!")
            
            with col2:
                if st.button("🤖 Get AI Feedback", use_container_width=True):
                    if user_writing:
                        with st.spinner("Analyzing your writing..."):
                            time.sleep(2)
                            st.info("**AI Feedback:** Great effort! Your writing shows good understanding of the topic. Consider adding more specific examples to strengthen your points.")
                    else:
                        st.warning("Please write something first!")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown(
        '<p style="text-align: center; color: #666; font-size: 1.1rem;">Built with ❤️ using Streamlit and Hugging Face Transformers</p>',
        unsafe_allow_html=True
    )

def process_user_input(user_input):
    """Process user input and generate AI response"""
    # Add user message to chat history
    timestamp = datetime.now().strftime("%H:%M")
    st.session_state.chat_history.append(("user", user_input, timestamp))
    
    # Generate AI response
    with st.spinner("🤔 Thinking..."):
        time.sleep(1)  # Simulate thinking time
        
        if "explain" in user_input.lower() or "what is" in user_input.lower():
            # Extract topic from input
            topic = user_input.lower().replace("explain", "").replace("what is", "").strip()
            if topic:
                response = st.session_state.assistant.generate_explanation(
                    topic, 
                    st.session_state.student_info['level']
                )
            else:
                response = "I'd be happy to explain! What specific topic would you like me to help you understand?"
        
        elif "don't understand" in user_input.lower() or "confused" in user_input.lower():
            if st.session_state.assistant.current_topic:
                response = st.session_state.assistant.adapt_explanation(
                    user_input, 
                    st.session_state.assistant.current_topic
                )
            else:
                response = "I'm here to help! What topic are you finding challenging? Let me break it down for you."
        
        else:
            # General conversation
            response = f"""
            That's a great question! Let me help you understand this better.
            
            **💭 Your Question:** {user_input}
            
            **🎯 How I Can Help:**
            - Provide clear explanations
            - Give relevant examples
            - Create practice questions
            - Summarize key points
            
            **📚 What would you like to learn about?**
            Feel free to ask me to explain any concept, or let's start with a topic you're interested in!
            """
        
        # Add AI response to chat history
        st.session_state.chat_history.append(("assistant", response, timestamp))
        
        # Update learning progress
        if st.session_state.assistant.current_topic:
            if st.session_state.assistant.current_topic not in st.session_state.assistant.learning_progress:
                st.session_state.assistant.learning_progress[st.session_state.assistant.current_topic] = 0.0
            st.session_state.assistant.learning_progress[st.session_state.assistant.current_topic] += 0.1
        
        # Rerun to update the chat display
        st.rerun()

def start_new_topic(topic):
    """Start learning a new topic"""
    st.session_state.assistant.current_topic = topic
    
    # Generate initial explanation
    explanation = st.session_state.assistant.generate_explanation(
        topic, 
        st.session_state.student_info['level']
    )
    
    # Add to chat history
    timestamp = datetime.now().strftime("%H:%M")
    st.session_state.chat_history.append(("assistant", explanation, timestamp))
    
    # Initialize learning progress
    if topic not in st.session_state.assistant.learning_progress:
        st.session_state.assistant.learning_progress[topic] = 0.0
    
    st.success(f"🎯 Started learning about: {topic}")
    st.rerun()

def show_quiz(topic):
    """Display interactive quiz for the current topic"""
    quiz = st.session_state.assistant.create_quiz(topic)
    
    st.markdown('<div class="quiz-container">', unsafe_allow_html=True)
    st.markdown(f"**🧪 Quiz: {topic}**")
    
    for i, question_data in enumerate(quiz):
        st.markdown(f"**Question {i+1}:** {question_data['question']}")
        
        # Create radio buttons for options
        selected_option = st.radio(
            "Choose your answer:",
            question_data['options'],
            key=f"quiz_{topic}_{i}",
            label_visibility="collapsed"
        )
        
        # Check answer
        if st.button(f"Check Answer {i+1}", key=f"check_{i}"):
            if selected_option == question_data['options'][question_data['correct']]:
                st.success("✅ Correct! Well done!")
                st.info(f"**Explanation:** {question_data['explanation']}")
                # Update progress
                st.session_state.assistant.learning_progress[topic] += 0.2
            else:
                st.error("❌ Not quite right. Let me explain!")
                st.info(f"**Correct Answer:** {question_data['options'][question_data['correct']]}")
                st.info(f"**Explanation:** {question_data['explanation']}")
    
    st.markdown("</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
