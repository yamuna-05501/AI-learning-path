from flask import Flask, render_template, request, jsonify
import json
import random

app = Flask(__name__)

# Sample data for learning paths
def generate_sample_learning_path(skill_level, interest, goal, languages, tools):
    # This function simulates what the API would return
    interests = interest.lower()
    
    # Different learning paths based on interests
    if "web" in interests or "frontend" in interests or "fullstack" in interests:
        return {
            "title": f"Web Development Path for {skill_level.capitalize()} Developers",
            "description": f"A comprehensive learning path to help you {goal} through web development.",
            "courses": [
                {"name": "HTML & CSS Fundamentals", "platform": "Coursera", "level": "Beginner", "duration": "2 weeks", "link": "#"},
                {"name": "JavaScript Mastery", "platform": "Udemy", "level": skill_level.capitalize(), "duration": "4 weeks", "link": "#"},
                {"name": "React.js Complete Guide", "platform": "Codecademy", "level": "Intermediate", "duration": "6 weeks", "link": "#"},
                {"name": "Node.js Backend Development", "platform": "Udacity", "level": "Advanced", "duration": "8 weeks", "link": "#"}
            ],
            "projects": [
                {"name": "Personal Portfolio Website", "description": "Build a responsive portfolio site", "technologies": ["HTML", "CSS", "JavaScript"], "duration": "1 week"},
                {"name": "E-commerce Application", "description": "Create a full-stack e-commerce platform", "technologies": ["React", "Node.js", "MongoDB"], "duration": "4 weeks"},
                {"name": "Real-time Chat App", "description": "Develop a chat application with WebSockets", "technologies": ["React", "Socket.io", "Express"], "duration": "2 weeks"}
            ],
            "checkpoints": [
                {"name": "HTML/CSS Proficiency", "description": "Create responsive layouts with CSS Grid and Flexbox", "week": 2},
                {"name": "JavaScript Fundamentals", "description": "Master DOM manipulation and ES6 features", "week": 4},
                {"name": "Framework Understanding", "description": "Build a complete application with React", "week": 8},
                {"name": "Backend Integration", "description": "Connect frontend to a custom API", "week": 12}
            ],
            "tutorials": [
                {"name": "CSS Grid Layout Tutorial", "type": "video", "duration": "2 hours", "link": "#"},
                {"name": "JavaScript Async/Await Guide", "type": "article", "duration": "45 minutes", "link": "#"},
                {"name": "React Hooks Explained", "type": "video", "duration": "3 hours", "link": "#"}
            ],
            "certifications": [
                {"name": "Frontend Web Developer Nanodegree", "issuer": "Udacity", "duration": "4 months", "link": "#"},
                {"name": "Full Stack Web Developer Certificate", "issuer": "freeCodeCamp", "duration": "6 months", "link": "#"},
                {"name": "AWS Certified Developer", "issuer": "Amazon", "duration": "3 months", "link": "#"}
            ],
            "platforms": [
                {"name": "freeCodeCamp", "description": "Free coding challenges and projects", "link": "https://www.freecodecamp.org/"},
                {"name": "Frontend Mentor", "description": "Real-world frontend challenges", "link": "https://www.frontendmentor.io/"},
                {"name": "CodePen", "description": "Social development environment", "link": "https://codepen.io/"}
            ],
            "timeline": [
                {"week": 1, "topics": ["HTML Basics", "CSS Fundamentals"], "activities": ["Build a simple page", "Complete Codecademy HTML course"]},
                {"week": 2, "topics": ["CSS Layouts", "Responsive Design"], "activities": ["Create a responsive portfolio", "Learn CSS Grid and Flexbox"]},
                {"week": 3, "topics": ["JavaScript Basics", "DOM Manipulation"], "activities": ["Build a calculator", "Create interactive web elements"]},
                {"week": 4, "topics": ["Advanced JavaScript", "ES6 Features"], "activities": ["Build a weather app", "Complete JavaScript30 challenge"]},
                {"week": 5, "topics": ["React Introduction", "Components"], "activities": ["Build a React todo app", "Learn React fundamentals"]},
                {"week": 6, "topics": ["React Hooks", "State Management"], "activities": ["Create a React portfolio", "Build a recipe app"]},
                {"week": 7, "topics": ["React Router", "API Integration"], "activities": ["Build a multi-page app", "Connect to a public API"]},
                {"week": 8, "topics": ["Node.js Basics", "Express Server"], "activities": ["Create a REST API", "Build a backend for your app"]}
            ]
        }
    elif "data" in interests or "machine" in interests or "ai" in interests:
        return {
            "title": f"Data Science Path for {skill_level.capitalize()} Learners",
            "description": f"A comprehensive learning path to help you {goal} through data science and AI.",
            "courses": [
                {"name": "Python for Data Science", "platform": "Coursera", "level": "Beginner", "duration": "3 weeks", "link": "#"},
                {"name": "Statistics Fundamentals", "platform": "edX", "level": skill_level.capitalize(), "duration": "4 weeks", "link": "#"},
                {"name": "Machine Learning Basics", "platform": "Coursera", "level": "Intermediate", "duration": "6 weeks", "link": "#"},
                {"name": "Deep Learning Specialization", "platform": "Coursera", "level": "Advanced", "duration": "12 weeks", "link": "#"}
            ],
            "projects": [
                {"name": "Data Analysis Project", "description": "Analyze a dataset and extract insights", "technologies": ["Python", "Pandas", "Matplotlib"], "duration": "2 weeks"},
                {"name": "Predictive Model", "description": "Build a machine learning model", "technologies": ["Scikit-learn", "NumPy"], "duration": "3 weeks"},
                {"name": "Neural Network Application", "description": "Create a deep learning solution", "technologies": ["TensorFlow", "Keras"], "duration": "4 weeks"}
            ],
            "checkpoints": [
                {"name": "Python Proficiency", "description": "Master Python for data analysis", "week": 3},
                {"name": "Statistical Understanding", "description": "Apply statistical methods to data", "week": 6},
                {"name": "ML Model Building", "description": "Create accurate predictive models", "week": 10},
                {"name": "Deep Learning Application", "description": "Implement neural networks", "week": 16}
            ],
            "tutorials": [
                {"name": "Pandas Data Analysis", "type": "video", "duration": "3 hours", "link": "#"},
                {"name": "Data Visualization Guide", "type": "article", "duration": "1 hour", "link": "#"},
                {"name": "Scikit-learn Tutorial", "type": "video", "duration": "4 hours", "link": "#"}
            ],
            "certifications": [
                {"name": "Data Science Professional Certificate", "issuer": "IBM", "duration": "6 months", "link": "#"},
                {"name": "Machine Learning Engineer", "issuer": "AWS", "duration": "5 months", "link": "#"},
                {"name": "TensorFlow Developer Certificate", "issuer": "Google", "duration": "3 months", "link": "#"}
            ],
            "platforms": [
                {"name": "Kaggle", "description": "Data science competitions and datasets", "link": "https://www.kaggle.com/"},
                {"name": "Colab", "description": "Cloud-based Jupyter notebooks", "link": "https://colab.research.google.com/"},
                {"name": "GitHub", "description": "Code repository and collaboration", "link": "https://github.com/"}
            ],
            "timeline": [
                {"week": 1, "topics": ["Python Basics", "Jupyter Notebooks"], "activities": ["Set up environment", "Complete Python basics"]},
                {"week": 2, "topics": ["Data Manipulation", "Pandas Library"], "activities": ["Clean a dataset", "Perform data wrangling"]},
                {"week": 3, "topics": ["Data Visualization", "Matplotlib/Seaborn"], "activities": ["Create visualizations", "Build a dashboard"]},
                {"week": 4, "topics": ["Statistics Fundamentals", "Probability"], "activities": ["Analyze distributions", "Calculate probabilities"]},
                {"week": 5, "topics": ["Machine Learning Intro", "Model Types"], "activities": ["Study ML concepts", "Explore algorithms"]},
                {"week": 6, "topics": ["Supervised Learning", "Regression"], "activities": ["Build a regression model", "Predict housing prices"]},
                {"week": 7, "topics": ["Classification", "Evaluation Metrics"], "activities": ["Create a classifier", "Evaluate model performance"]},
                {"week": 8, "topics": ["Neural Networks", "TensorFlow Basics"], "activities": ["Build a simple NN", "Learn TensorFlow basics"]}
            ]
        }
    else:
        return {
            "title": f"{interest.capitalize()} Learning Path for {skill_level.capitalize()} Level",
            "description": f"A comprehensive learning path to help you {goal} through {interest}.",
            "courses": [
                {"name": f"Introduction to {interest}", "platform": "Coursera", "level": "Beginner", "duration": "3 weeks", "link": "#"},
                {"name": f"Intermediate {interest} Concepts", "platform": "Udemy", "level": "Intermediate", "duration": "5 weeks", "link": "#"},
                {"name": f"Advanced {interest} Techniques", "platform": "edX", "level": "Advanced", "duration": "7 weeks", "link": "#"}
            ],
            "projects": [
                {"name": f"Basic {interest} Project", "description": "Apply fundamental concepts", "technologies": ["Basic Tools"], "duration": "2 weeks"},
                {"name": f"Intermediate {interest} Application", "description": "Build a functional application", "technologies": ["Standard Tools"], "duration": "3 weeks"},
                {"name": f"Advanced {interest} System", "description": "Create a complex system", "technologies": ["Advanced Tools"], "duration": "4 weeks"}
            ],
            "checkpoints": [
                {"name": "Fundamentals Mastery", "description": "Understand core concepts", "week": 3},
                {"name": "Application Development", "description": "Build functional projects", "week": 6},
                {"name": "Advanced Techniques", "description": "Implement complex features", "week": 10}
            ],
            "tutorials": [
                {"name": f"{interest} Basics Tutorial", "type": "video", "duration": "3 hours", "link": "#"},
                {"name": f"{interest} Project Guide", "type": "article", "duration": "1 hour", "link": "#"}
            ],
            "certifications": [
                {"name": f"{interest} Professional Certificate", "issuer": "Industry Association", "duration": "4 months", "link": "#"}
            ],
            "platforms": [
                {"name": "Official Documentation", "description": "Primary learning resource", "link": "#"},
                {"name": "Community Forum", "description": "Get help from experts", "link": "#"}
            ],
            "timeline": [
                {"week": 1, "topics": ["Fundamentals", "Basic Concepts"], "activities": ["Set up environment", "Learn basics"]},
                {"week": 2, "topics": ["Core Principles", "Standard Practices"], "activities": ["Build small exercises", "Follow tutorials"]},
                {"week": 3, "topics": ["Application", "Implementation"], "activities": ["Start first project", "Join community"]},
                {"week": 4, "topics": ["Advanced Topics", "Optimization"], "activities": ["Refine project", "Study best practices"]}
            ]
        }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-roadmap', methods=['POST'])
def generate_roadmap():
    # Get user input from the form
    skill_level = request.form['skillLevel']
    interest = request.form['interest']
    goal = request.form['goal']
    languages = request.form.get('languages', '')
    tools = request.form.get('tools', '')
    
    # Generate sample learning path data
    roadmap_data = generate_sample_learning_path(skill_level, interest, goal, languages, tools)
    
    # Return the roadmap data as JSON
    return jsonify(roadmap_data)

if __name__ == '__main__':
    app.run(debug=True)