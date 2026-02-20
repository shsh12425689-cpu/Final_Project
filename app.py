from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
from config import config
from models.model_loader import career_model
from utils.helpers import (
    validate_input, sanitize_input, format_skills_list, 
    calculate_profile_completeness, get_career_roadmap
)
import os
import json
from datetime import datetime

# Create Flask app
app = Flask(__name__)

# Load configuration
env = os.environ.get('FLASK_ENV', 'development')
app.config.from_object(config[env])

# Enable CORS
CORS(app)

# ==================== LOAD MODELS AT STARTUP ====================
print("\n" + "="*70)
print("🚀 Starting AI Career Guidance System")
print("="*70)

# Load ML models immediately
with app.app_context():
    success = career_model.load_models()
    if success:
        print("✅ All models loaded successfully!")
        model_info = career_model.get_model_info()
        print(f"📊 Model: {model_info.get('best_model', {}).get('name', 'N/A')}")
        print(f"🎯 Accuracy: {model_info.get('best_model', {}).get('accuracy', 0) * 100:.2f}%")
        print(f"💼 Total Careers: {model_info.get('num_careers', 0)}")
    else:
        print("❌ Warning: Models failed to load!")
        print("⚠️  Please ensure 'saved_models/' directory exists with all model files")

print("="*70)
print(f"🌐 Server will start at: http://localhost:{os.environ.get('PORT', 5001)}")
print("="*70 + "\n")

# ==================== ROUTES ====================

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/career-form')
def career_form():
    """Career assessment form page"""
    careers = career_model.get_all_careers()
    return render_template('career_form.html', careers=careers)

@app.route('/about')
def about():
    """About page"""
    model_info = career_model.get_model_info()
    return render_template('about.html', model_info=model_info)

@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    model_info = career_model.get_model_info()
    return render_template('dashboard.html', model_info=model_info)

# ==================== API ENDPOINTS ====================

@app.route('/api/predict', methods=['POST'])
def predict_career():
    """API endpoint for career prediction"""
    try:
        # Check if models are loaded
        if not career_model.loaded:
            return jsonify({
                'success': False,
                'error': 'Models not loaded. Please restart the server.'
            }), 503
        
        # Get form data
        data = request.form if request.form else request.json
        
        # Sanitize inputs
        it_skills = sanitize_input(data.get('it_skills', ''))
        soft_skills = sanitize_input(data.get('soft_skills', ''))
        education = sanitize_input(data.get('education', ''))
        experience = sanitize_input(data.get('experience', ''))
        description = sanitize_input(data.get('description', ''))
        query = sanitize_input(data.get('query', ''))
        top_n = int(data.get('top_n', 5))
        
        # Calculate profile completeness
        profile_completeness = calculate_profile_completeness(data)
        
        # Get predictions
        results = career_model.predict_career(
            it_skills=it_skills,
            soft_skills=soft_skills,
            education=education,
            experience=experience,
            description=description,
            query=query,
            top_n=top_n
        )
        
        if results['success']:
            # Add roadmap for top career
            top_career = results['recommendations'][0]['career']
            roadmap = get_career_roadmap(top_career)
            results['roadmap'] = roadmap
            results['profile_completeness'] = profile_completeness
            
            # Store in session
            session['last_prediction'] = {
                'results': results,
                'input_data': data,
                'timestamp': datetime.now().isoformat()
            }
        
        return jsonify(results)
        
    except Exception as e:
        print(f"❌ Error in prediction: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/careers', methods=['GET'])
def get_careers():
    """API endpoint to get all career options"""
    try:
        if not career_model.loaded:
            return jsonify({
                'success': False,
                'error': 'Models not loaded'
            }), 503
            
        careers = career_model.get_all_careers()
        return jsonify({
            'success': True,
            'careers': careers,
            'total': len(careers)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/career/<career_name>/roadmap', methods=['GET'])
def get_roadmap(career_name):
    """API endpoint to get career roadmap"""
    try:
        roadmap = get_career_roadmap(career_name)
        return jsonify({
            'success': True,
            'career': career_name,
            'roadmap': roadmap
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/model-info', methods=['GET'])
def get_model_info():
    """API endpoint to get model information"""
    try:
        if not career_model.loaded:
            return jsonify({
                'success': False,
                'error': 'Models not loaded'
            }), 503
            
        info = career_model.get_model_info()
        return jsonify({
            'success': True,
            'model_info': info
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/results')
def results():
    """Results page"""
    prediction_data = session.get('last_prediction')
    
    if not prediction_data:
        return redirect(url_for('career_form'))
    
    return render_template('results.html', 
                         results=prediction_data['results'],
                         input_data=prediction_data['input_data'])

# ==================== HEALTH CHECK ====================

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'models_loaded': career_model.loaded,
        'timestamp': datetime.now().isoformat()
    })

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    if request.path.startswith('/api/'):
        return jsonify({
            'success': False,
            'error': 'Endpoint not found'
        }), 404
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    if request.path.startswith('/api/'):
        return jsonify({
            'success': False,
            'error': 'Internal server error'
        }), 500
    return render_template('500.html'), 500

@app.errorhandler(503)
def service_unavailable(error):
    """Handle 503 errors"""
    return jsonify({
        'success': False,
        'error': 'Service temporarily unavailable'
    }), 503

# ==================== TEMPLATE FILTERS ====================

@app.template_filter('format_date')
def format_date(date_string):
    """Format date string"""
    try:
        date = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
        return date.strftime('%B %d, %Y')
    except:
        return date_string

@app.template_filter('percentage')
def format_percentage(value):
    """Format as percentage"""
    return f"{value:.1f}%"

# ==================== RUN APP ====================

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    debug = os.environ.get('FLASK_ENV', 'development') == 'development'
    
    app.run(host='0.0.0.0', port=port, debug=debug)
