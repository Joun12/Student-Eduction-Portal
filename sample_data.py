"""
Sample educational content and data for AI Education Assistant
This file contains pre-built examples, explanations, and quiz questions
"""

# Sample educational content for different subjects
EDUCATIONAL_CONTENT = {
    "Mathematics": {
        "Algebra": {
            "definition": "Algebra is a branch of mathematics that deals with symbols and the rules for manipulating these symbols to solve equations and understand relationships between variables.",
            "key_concepts": [
                "Variables and constants",
                "Equations and inequalities",
                "Functions and graphs",
                "Polynomials and factoring"
            ],
            "real_world_examples": [
                "Calculating loan payments",
                "Designing computer graphics",
                "Analyzing population growth",
                "Optimizing business operations"
            ],
            "difficulty_levels": {
                "school": "Basic operations with variables, simple equations",
                "college": "Complex equations, functions, graphing",
                "university": "Abstract algebra, group theory, linear algebra"
            }
        },
        "Calculus": {
            "definition": "Calculus is the mathematical study of continuous change, focusing on derivatives, integrals, and limits to understand how quantities change over time or space.",
            "key_concepts": [
                "Limits and continuity",
                "Derivatives and rates of change",
                "Integrals and accumulation",
                "Applications in physics and engineering"
            ],
            "real_world_examples": [
                "Motion and velocity calculations",
                "Area and volume computations",
                "Optimization problems",
                "Population growth modeling"
            ],
            "difficulty_levels": {
                "school": "Basic concepts and intuition",
                "college": "Derivatives, integrals, applications",
                "university": "Multivariable calculus, analysis"
            }
        }
    },
    "Physics": {
        "Mechanics": {
            "definition": "Mechanics is the branch of physics that deals with the motion of objects and the forces that cause or change this motion.",
            "key_concepts": [
                "Newton's laws of motion",
                "Kinematics and dynamics",
                "Energy and momentum",
                "Gravitation and orbits"
            ],
            "real_world_examples": [
                "Car crashes and safety",
                "Satellite orbits",
                "Sports and athletics",
                "Building and bridge design"
            ],
            "difficulty_levels": {
                "school": "Basic motion concepts, simple forces",
                "college": "Newton's laws, energy conservation",
                "university": "Lagrangian mechanics, advanced dynamics"
            }
        },
        "Quantum Physics": {
            "definition": "Quantum physics is the study of matter and energy at the atomic and subatomic level, where classical physics breaks down and quantum effects become dominant.",
            "key_concepts": [
                "Wave-particle duality",
                "Uncertainty principle",
                "Quantum superposition",
                "Quantum entanglement"
            ],
            "real_world_examples": [
                "Computer chips and transistors",
                "Medical imaging (MRI)",
                "Quantum computing",
                "Laser technology"
            ],
            "difficulty_levels": {
                "school": "Basic quantum concepts and history",
                "college": "Mathematical foundations, wave functions",
                "university": "Advanced quantum mechanics, field theory"
            }
        }
    },
    "Chemistry": {
        "Organic Chemistry": {
            "definition": "Organic chemistry is the study of carbon-containing compounds and their reactions, forming the basis for understanding life and many synthetic materials.",
            "key_concepts": [
                "Carbon bonding and structure",
                "Functional groups",
                "Reaction mechanisms",
                "Stereochemistry"
            ],
            "real_world_examples": [
                "Pharmaceutical drugs",
                "Plastics and polymers",
                "Food and nutrition",
                "Fossil fuels"
            ],
            "difficulty_levels": {
                "school": "Basic organic compounds, simple reactions",
                "college": "Reaction mechanisms, synthesis",
                "university": "Advanced synthesis, spectroscopy"
            }
        }
    },
    "Biology": {
        "Cell Biology": {
            "definition": "Cell biology is the study of cells, the basic units of life, including their structure, function, and interactions.",
            "key_concepts": [
                "Cell structure and organelles",
                "Cell division and reproduction",
                "Cell signaling and communication",
                "Cellular metabolism"
            ],
            "real_world_examples": [
                "Cancer research and treatment",
                "Stem cell therapy",
                "Genetic engineering",
                "Disease prevention"
            ],
            "difficulty_levels": {
                "school": "Basic cell structure, simple functions",
                "college": "Detailed organelles, cell processes",
                "university": "Molecular mechanisms, research applications"
            }
        }
    }
}

# Sample quiz questions for different subjects
SAMPLE_QUIZ_QUESTIONS = {
    "Mathematics": {
        "Algebra": [
            {
                "question": "What is a variable in algebra?",
                "options": [
                    "A fixed number",
                    "A symbol that represents an unknown value",
                    "A mathematical operation",
                    "A type of equation"
                ],
                "correct": 1,
                "explanation": "A variable is a symbol (usually a letter) that represents an unknown value that can change. For example, in the equation x + 5 = 10, 'x' is a variable representing the unknown number.",
                "difficulty": "easy"
            },
            {
                "question": "What is the solution to the equation 2x + 3 = 11?",
                "options": ["x = 4", "x = 5", "x = 6", "x = 7"],
                "correct": 0,
                "explanation": "To solve 2x + 3 = 11, subtract 3 from both sides: 2x = 8, then divide both sides by 2: x = 4.",
                "difficulty": "medium"
            }
        ],
        "Calculus": [
            {
                "question": "What does a derivative represent?",
                "options": [
                    "The area under a curve",
                    "The rate of change of a function",
                    "The maximum value of a function",
                    "The minimum value of a function"
                ],
                "correct": 1,
                "explanation": "A derivative represents the rate of change of a function at any given point. It tells us how fast the function is changing at that specific location.",
                "difficulty": "medium"
            }
        ]
    },
    "Physics": {
        "Mechanics": [
            {
                "question": "What is Newton's First Law of Motion?",
                "options": [
                    "F = ma",
                    "An object in motion stays in motion unless acted upon by a force",
                    "For every action there is an equal and opposite reaction",
                    "Gravity is a force of attraction between masses"
                ],
                "correct": 1,
                "explanation": "Newton's First Law states that an object will remain at rest or in uniform motion in a straight line unless acted upon by an external force. This is also called the law of inertia.",
                "difficulty": "easy"
            }
        ]
    }
}

# Sample explanations for common student questions
COMMON_QUESTIONS = {
    "I don't understand this concept": {
        "response_template": "Let me break down {topic} into simpler parts. Think of it like building with blocks - we start with the basics and build up to more complex ideas.",
        "suggestions": [
            "Let's start with a simple example",
            "Can you tell me what specific part is unclear?",
            "Let me use a real-world analogy",
            "Would you like to see this step by step?"
        ]
    },
    "Can you give me more examples": {
        "response_template": "Absolutely! Examples make {topic} much clearer. Let me show you several different scenarios where this concept applies.",
        "suggestions": [
            "Here are some everyday examples",
            "Let me show you how this works in practice",
            "Here's a step-by-step example",
            "Let's work through a problem together"
        ]
    },
    "How does this relate to other subjects": {
        "response_template": "Great question! {topic} connects to many other areas of study. Understanding this concept helps you in multiple subjects.",
        "suggestions": [
            "This concept appears in several subjects",
            "Let me show you the connections",
            "Understanding this helps with other topics",
            "This is a fundamental building block"
        ]
    }
}

# Learning path suggestions
LEARNING_PATHS = {
    "Mathematics": {
        "beginner": ["Basic Arithmetic", "Fractions and Decimals", "Basic Algebra", "Geometry Basics"],
        "intermediate": ["Advanced Algebra", "Trigonometry", "Pre-Calculus", "Statistics"],
        "advanced": ["Calculus", "Linear Algebra", "Differential Equations", "Abstract Algebra"]
    },
    "Physics": {
        "beginner": ["Basic Mechanics", "Simple Machines", "Energy and Work", "Basic Electricity"],
        "intermediate": ["Advanced Mechanics", "Waves and Sound", "Optics", "Thermodynamics"],
        "advanced": ["Quantum Physics", "Relativity", "Particle Physics", "Astrophysics"]
    },
    "Chemistry": {
        "beginner": ["Atoms and Molecules", "Chemical Bonding", "Chemical Reactions", "Acids and Bases"],
        "intermediate": ["Organic Chemistry", "Biochemistry", "Analytical Chemistry", "Physical Chemistry"],
        "advanced": ["Advanced Organic Synthesis", "Computational Chemistry", "Materials Science", "Chemical Engineering"]
    }
}

# Achievement badges and rewards
ACHIEVEMENTS = {
    "learning_milestones": {
        "first_topic": {
            "name": "🎯 First Steps",
            "description": "Completed your first learning topic",
            "points": 10
        },
        "quiz_master": {
            "name": "🧪 Quiz Master",
            "description": "Scored 100% on a quiz",
            "points": 25
        },
        "consistent_learner": {
            "name": "📚 Bookworm",
            "description": "Studied for 7 consecutive days",
            "points": 50
        },
        "subject_expert": {
            "name": "🏆 Subject Expert",
            "description": "Mastered all topics in a subject",
            "points": 100
        }
    },
    "special_achievements": {
        "speed_learner": {
            "name": "⚡ Speed Learner",
            "description": "Completed 5 topics in one day",
            "points": 75
        },
        "helpful_student": {
            "name": "🤝 Helpful Student",
            "description": "Asked 20 thoughtful questions",
            "points": 30
        }
    }
}

# Study tips and best practices
STUDY_TIPS = {
    "general": [
        "Break complex topics into smaller, manageable parts",
        "Use real-world examples to understand abstract concepts",
        "Practice regularly with quizzes and exercises",
        "Ask questions when something is unclear",
        "Connect new concepts to things you already know"
    ],
    "mathematics": [
        "Practice solving problems step by step",
        "Draw diagrams to visualize concepts",
        "Check your work by working backwards",
        "Learn the underlying principles, not just formulas",
        "Use estimation to verify your answers"
    ],
    "physics": [
        "Understand the physical meaning behind equations",
        "Use free-body diagrams for mechanics problems",
        "Think about units and dimensions",
        "Consider limiting cases and special situations",
        "Relate concepts to everyday experiences"
    ],
    "chemistry": [
        "Understand the periodic table trends",
        "Practice balancing chemical equations",
        "Learn common reaction patterns",
        "Use molecular models when possible",
        "Connect macroscopic observations to molecular behavior"
    ]
}

# Motivational messages
MOTIVATIONAL_MESSAGES = [
    "🎯 Every expert was once a beginner. You're making great progress!",
    "💡 Learning is a journey, not a destination. Enjoy the process!",
    "🚀 Your curiosity is your superpower. Keep asking questions!",
    "🌟 Every challenge you overcome makes you stronger and smarter!",
    "📚 Knowledge is the best investment you can make in yourself!",
    "🔬 Science is not just about facts, it's about understanding the world around you!",
    "🎓 Education opens doors to endless possibilities!",
    "💪 You have the power to understand anything you set your mind to!"
]

