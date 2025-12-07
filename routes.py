import json
import uuid
from flask import render_template, request, redirect, url_for, session, flash, jsonify
from app import db
from models import User, Feedback, UserSession
from data_service import DataService
from ai_service import AIService
import logging

# Get the current app context
from flask import current_app as app

@app.route('/')
def index():
    """Home page with language selection"""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    data_service = DataService()
    language = session.get('language', 'english')
    lang_data = data_service.get_language_data(language)
    
    if request.method == 'POST':
        try:
            # Get form data (removed email)
            name = request.form.get('name')
            phone = request.form.get('phone')
            state = request.form.get('state')
            district = request.form.get('district')
            village = request.form.get('village')
            land_size = float(request.form.get('land_size', 0))
            crops = request.form.getlist('crops')
            language = request.form.get('language', 'english')
            
            # Validate required fields (removed email validation)
            if not all([name, phone, state, district, village, land_size]):
                flash('All required fields must be filled', 'error')
                return render_template('register.html', lang_data=lang_data, language=language)
            
            # Check if phone already exists
            existing_user = User.query.filter_by(phone=phone).first()
            if existing_user:
                flash('Phone number already registered', 'error')
                return render_template('register.html', lang_data=lang_data, language=language)
            
            # Create new user (removed email field)
            user = User(
                name=name,
                phone=phone,
                state=state,
                district=district,
                village=village,
                land_size=land_size,
                crops=json.dumps(crops),
                language=language
            )
            
            db.session.add(user)
            db.session.commit()
            
            # Store user in session
            session['user_id'] = user.id
            session['language'] = language
            
            flash('Registration successful!', 'success')
            return redirect(url_for('dashboard'))
            
        except Exception as e:
            logging.error(f"Registration error: {e}")
            flash('Registration failed. Please try again.', 'error')
            return render_template('register.html', lang_data=lang_data, language=language)
    
    return render_template('register.html', lang_data=lang_data, language=language)

@app.route('/dashboard')
def dashboard():
    """User dashboard"""
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('index'))
    
    user = User.query.get(user_id)
    if not user:
        return redirect(url_for('index'))
    
    # Get AI recommendations
    ai_service = AIService()
    recommendations = ai_service.get_user_recommendations(user)
    
    # Get data service
    data_service = DataService()
    
    return render_template('dashboard.html', 
                         user=user, 
                         recommendations=recommendations,
                         language=session.get('language', 'english'))

@app.route('/schemes')
def schemes():
    """Government schemes page"""
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('index'))
    
    user = User.query.get(user_id)
    data_service = DataService()
    schemes_data = data_service.get_government_schemes()
    
    # Get AI recommendations
    ai_service = AIService()
    recommendations = ai_service.get_scheme_recommendations(user)
    
    return render_template('schemes.html', 
                         schemes_data=schemes_data,
                         recommendations=recommendations,
                         user=user,
                         language=session.get('language', 'english'))

@app.route('/banks')
def banks():
    """Bank loans and schemes page"""
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('index'))
    
    user = User.query.get(user_id)
    data_service = DataService()
    bank_data = data_service.get_bank_services()
    
    # Get AI recommendations for loans
    ai_service = AIService()
    recommendations = ai_service.get_loan_recommendations(user)
    
    return render_template('banks.html', 
                         bank_data=bank_data,
                         recommendations=recommendations,
                         user=user,
                         language=session.get('language', 'english'))

@app.route('/ngos')
def ngos():
    """NGO support page"""
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('index'))
    
    user = User.query.get(user_id)
    data_service = DataService()
    ngos_data = data_service.get_ngos()
    
    return render_template('ngos.html', 
                         ngos_data=ngos_data,
                         user=user,
                         language=session.get('language', 'english'))

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    """Feedback page"""
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('index'))
    
    user = User.query.get(user_id)
    
    if request.method == 'POST':
        try:
            rating = int(request.form.get('rating', 0))
            feedback_text = request.form.get('feedback_text', '')
            feedback_type = request.form.get('feedback_type', 'text')
            
            if rating < 1 or rating > 5:
                flash('Please select a valid rating (1-5 stars)', 'error')
                return render_template('feedback.html', user=user, language=session.get('language', 'english'))
            
            # Create feedback record
            feedback_record = Feedback(
                user_id=user_id,
                rating=rating,
                feedback_text=feedback_text,
                feedback_type=feedback_type
            )
            
            db.session.add(feedback_record)
            db.session.commit()
            
            flash('Thank you for your feedback!', 'success')
            return redirect(url_for('dashboard'))
            
        except Exception as e:
            logging.error(f"Feedback submission error: {e}")
            flash('Failed to submit feedback. Please try again.', 'error')
    
    return render_template('feedback.html', 
                         user=user,
                         language=session.get('language', 'english'))

@app.route('/set_language/<language>')
def set_language(language):
    """Set user language preference"""
    if language in ['english', 'hindi', 'marathi']:
        session['language'] = language
        
        # Update user record if logged in
        user_id = session.get('user_id')
        if user_id:
            user = User.query.get(user_id)
            if user:
                user.language = language
                db.session.commit()
    
    return redirect(request.referrer or url_for('index'))

@app.route('/api/speak_text', methods=['POST'])
def speak_text():
    """API endpoint for text-to-speech"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        language = data.get('language', 'english')
        
        # This would integrate with a TTS service
        # For now, return success
        return jsonify({'status': 'success', 'message': 'Text spoken successfully'})
        
    except Exception as e:
        logging.error(f"TTS error: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    flash('You have been logged out successfully', 'info')
    return redirect(url_for('index'))

# Error handlers
@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500