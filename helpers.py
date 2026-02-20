from functools import wraps
from flask import jsonify, request
import re

def validate_input(required_fields=None):
    """Decorator to validate request input"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if required_fields:
                missing_fields = []
                for field in required_fields:
                    if field not in request.form and field not in request.json:
                        missing_fields.append(field)
                
                if missing_fields:
                    return jsonify({
                        'success': False,
                        'error': f"Missing required fields: {', '.join(missing_fields)}"
                    }), 400
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def sanitize_input(text, max_length=5000):
    """Sanitize user input"""
    if not text:
        return ''
    
    # Convert to string and limit length
    text = str(text)[:max_length]
    
    # Remove potentially dangerous characters
    text = re.sub(r'[<>\"\'`]', '', text)
    
    return text.strip()

def format_skills_list(skills_string):
    """Format comma-separated skills into a list"""
    if not skills_string:
        return []
    
    skills = [s.strip() for s in skills_string.split(',') if s.strip()]
    return skills

def calculate_profile_completeness(data):
    """Calculate how complete the user profile is"""
    fields = ['it_skills', 'soft_skills', 'education', 'experience', 'description']
    filled_fields = sum(1 for field in fields if data.get(field, '').strip())
    
    completeness = (filled_fields / len(fields)) * 100
    
    if completeness >= 80:
        status = 'Excellent'
        color = 'success'
    elif completeness >= 60:
        status = 'Good'
        color = 'info'
    elif completeness >= 40:
        status = 'Fair'
        color = 'warning'
    else:
        status = 'Poor'
        color = 'danger'
    
    return {
        'percentage': round(completeness, 1),
        'status': status,
        'color': color
    }

def get_career_roadmap(career_name):
    """Get career roadmap suggestions"""
    roadmaps = {
        'Collaborative Manipulation Roboticist': {
            'skills_needed': ['ROS', 'Python', 'C++', 'Machine Learning', 'Computer Vision'],
            'courses': ['Advanced Robotics', 'AI for Robotics', 'Control Systems'],
            'certifications': ['ROS Developer', 'Robotics Specialization'],
            'timeline': '2-3 years',
            'salary_range': '$80,000 - $150,000'
        },
        'Software Engineer - Innovation Lab': {
            'skills_needed': ['Java', 'Python', 'React', 'Cloud Computing', 'Agile'],
            'courses': ['Full Stack Development', 'Cloud Architecture', 'DevOps'],
            'certifications': ['AWS Certified', 'Azure Developer'],
            'timeline': '1-2 years',
            'salary_range': '$70,000 - $130,000'
        },
        'Director, Standards & Strategy': {
            'skills_needed': ['Strategic Planning', 'Technical Writing', 'Leadership'],
            'courses': ['Business Strategy', 'Technical Communication', 'Management'],
            'certifications': ['PMP', 'MBA'],
            'timeline': '5-7 years',
            'salary_range': '$120,000 - $200,000'
        },
        'Business Strategy Consultant': {
            'skills_needed': ['Business Analysis', 'Data Analytics', 'Communication'],
            'courses': ['Business Strategy', 'Data Science', 'Consulting'],
            'certifications': ['MBA', 'Certified Management Consultant'],
            'timeline': '3-5 years',
            'salary_range': '$90,000 - $160,000'
        }
    }
    
    # Default roadmap
    default = {
        'skills_needed': ['Industry-specific skills', 'Communication', 'Problem-solving'],
        'courses': ['Professional development courses', 'Industry certifications'],
        'certifications': ['Relevant industry certifications'],
        'timeline': '2-4 years',
        'salary_range': 'Varies by location and experience'
    }
    
    return roadmaps.get(career_name, default)
