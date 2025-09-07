"""
Configuration file for AI Education Assistant
Customize settings, models, and behavior here
"""

# AI Model Configuration
AI_MODELS = {
    "text_generation": {
        "model_name": "microsoft/DialoGPT-medium",
        "max_length": 1000,
        "temperature": 0.7,
        "top_p": 0.9
    },
    "question_answering": {
        "model_name": "deepset/roberta-base-squad2",
        "max_answer_length": 50,
        "handle_impossible_answer": True
    },
    "summarization": {
        "model_name": "facebook/bart-large-cnn",
        "max_length": 130,
        "min_length": 30,
        "do_sample": False
    },
    "classification": {
        "model_name": "distilbert-base-uncased-finetuned-sst-2-english",
        "return_all_scores": True
    }
}

# Academic Level Configuration
ACADEMIC_LEVELS = {
    "school": {
        "style": "simple and visual",
        "examples": "real-world analogies",
        "complexity": "basic concepts",
        "pace": "slow and steady",
        "max_explanation_length": 300,
        "use_analogies": True,
        "include_visual_descriptions": True
    },
    "college": {
        "style": "balanced and practical",
        "examples": "practical applications",
        "complexity": "intermediate concepts",
        "pace": "moderate",
        "max_explanation_length": 500,
        "use_analogies": True,
        "include_visual_descriptions": False
    },
    "university": {
        "style": "detailed and analytical",
        "examples": "research-based examples",
        "complexity": "advanced concepts",
        "pace": "fast-paced",
        "max_explanation_length": 800,
        "use_analogies": False,
        "include_visual_descriptions": False
    }
}

# Subject-Specific Configuration
SUBJECT_CONFIGS = {
    "Mathematics": {
        "difficulty_levels": ["basic", "intermediate", "advanced"],
        "include_formulas": True,
        "include_examples": True,
        "include_practice_problems": True,
        "visual_aids": ["graphs", "diagrams", "step_by_step"]
    },
    "Physics": {
        "difficulty_levels": ["conceptual", "mathematical", "theoretical"],
        "include_formulas": True,
        "include_examples": True,
        "include_practice_problems": True,
        "visual_aids": ["diagrams", "animations", "real_world_examples"]
    },
    "Chemistry": {
        "difficulty_levels": ["molecular", "reaction", "theoretical"],
        "include_formulas": True,
        "include_examples": True,
        "include_practice_problems": True,
        "visual_aids": ["molecular_models", "reaction_diagrams", "lab_examples"]
    },
    "Biology": {
        "difficulty_levels": ["cellular", "organismal", "ecological"],
        "include_formulas": False,
        "include_examples": True,
        "include_practice_problems": True,
        "visual_aids": ["diagrams", "microscopic_images", "ecosystem_maps"]
    },
    "History": {
        "difficulty_levels": ["chronological", "thematic", "analytical"],
        "include_formulas": False,
        "include_examples": True,
        "include_practice_problems": False,
        "visual_aids": ["timelines", "maps", "historical_images"]
    },
    "Literature": {
        "difficulty_levels": ["reading", "analysis", "criticism"],
        "include_formulas": False,
        "include_examples": True,
        "include_practice_problems": False,
        "visual_aids": ["text_examples", "character_maps", "plot_diagrams"]
    },
    "Computer Science": {
        "difficulty_levels": ["programming", "algorithms", "theory"],
        "include_formulas": True,
        "include_examples": True,
        "include_practice_problems": True,
        "visual_aids": ["code_examples", "flowcharts", "system_diagrams"]
    },
    "Economics": {
        "difficulty_levels": ["micro", "macro", "applied"],
        "include_formulas": True,
        "include_examples": True,
        "include_practice_problems": True,
        "visual_aids": ["graphs", "charts", "case_studies"]
    }
}

# Quiz Configuration
QUIZ_CONFIG = {
    "default_difficulty": "medium",
    "questions_per_quiz": 3,
    "time_limit_per_question": 60,  # seconds
    "scoring": {
        "correct_answer": 10,
        "partial_credit": 5,
        "bonus_for_speed": 2
    },
    "difficulty_progression": {
        "easy": {"threshold": 0.0, "next_level": "medium"},
        "medium": {"threshold": 0.3, "next_level": "hard"},
        "hard": {"threshold": 0.7, "next_level": "expert"}
    }
}

# Learning Progress Configuration
PROGRESS_CONFIG = {
    "tracking_enabled": True,
    "auto_save_interval": 300,  # seconds
    "progress_thresholds": {
        "beginner": 0.0,
        "intermediate": 0.3,
        "advanced": 0.7,
        "expert": 0.9
    },
    "achievement_badges": {
        "first_topic": "🎯 First Steps",
        "quiz_master": "🧪 Quiz Master",
        "consistent_learner": "📚 Bookworm",
        "subject_expert": "🏆 Subject Expert"
    }
}

# UI Configuration
UI_CONFIG = {
    "theme": {
        "primary_color": "#1f77b4",
        "secondary_color": "#ff7f0e",
        "background_color": "#ffffff",
        "text_color": "#333333"
    },
    "layout": {
        "sidebar_width": 300,
        "main_content_width": 800,
        "chat_height": 600,
        "max_chat_messages": 50
    },
    "animations": {
        "enable_loading_animations": True,
        "enable_transitions": True,
        "loading_message_duration": 2
    }
}

# Chat Configuration
CHAT_CONFIG = {
    "max_conversation_history": 100,
    "context_window": 10,  # Number of previous messages to consider
    "response_generation": {
        "max_retries": 3,
        "timeout": 30,
        "fallback_response": "I'm having trouble processing that right now. Could you rephrase your question?"
    },
    "profanity_filter": True,
    "sentiment_analysis": True
}

# Performance Configuration
PERFORMANCE_CONFIG = {
    "model_caching": True,
    "cache_directory": "./model_cache",
    "max_cache_size": "5GB",
    "parallel_processing": False,
    "memory_optimization": True,
    "gpu_acceleration": False  # Set to True if CUDA is available
}

# Security Configuration
SECURITY_CONFIG = {
    "input_sanitization": True,
    "rate_limiting": True,
    "max_requests_per_minute": 60,
    "session_timeout": 3600,  # 1 hour
    "data_encryption": False  # Set to True for production use
}

# Export Configuration
EXPORT_CONFIG = {
    "supported_formats": ["pdf", "txt", "json"],
    "include_chat_history": True,
    "include_progress_data": True,
    "include_quiz_results": True,
    "max_export_size": "10MB"
}

# Default Settings
DEFAULT_SETTINGS = {
    "student_name": "",
    "academic_level": "college",
    "subjects_of_interest": [],
    "learning_goals": "",
    "preferred_learning_style": "visual",
    "notification_preferences": {
        "email_notifications": False,
        "progress_reminders": True,
        "achievement_alerts": True
    }
}

# Feature Flags
FEATURE_FLAGS = {
    "advanced_analytics": True,
    "social_learning": False,
    "gamification": True,
    "adaptive_learning": True,
    "voice_interaction": False,
    "multilingual_support": False,
    "offline_mode": False
}

