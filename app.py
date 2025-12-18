"""
GeoTutor ITS Flask Application

"""

from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import os
from backend.ontology_handler import OntologyHandler
from backend.problem_generator import ProblemGenerator
from backend.assessment_engine import AssessmentEngine
from backend.student_model import StudentModel

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'geotutor_secret_key_2024'
CORS(app)

# Initialize ontology handler
ontology_path = os.path.join(os.path.dirname(__file__), 'data', 'GeoTutor_Ontology_new.owl')

print("=" * 60)
print("🚀 STARTING GEOTUTOR ITS V2")
print("=" * 60)

try:
    print(f"Loading ontology from: {ontology_path}")
    ontology = OntologyHandler(ontology_path)
    print(" Ontology loaded successfully")
    
    hint_count = ontology.get_hint_count()
    print(f" {hint_count} hints available in ontology")
    
    problem_generator = ProblemGenerator(ontology)
    assessment_engine = AssessmentEngine(ontology)
    
    print(" All components initialized")
    print("=" * 60)
    
except Exception as e:
    print(f" Error loading ontology: {str(e)}")
    print("Please check that the ontology file exists at:", ontology_path)
    exit(1)


def ensure_student_model():
    """Ensure student model exists in session"""
    if 'student_model' not in session:
        session['student_model'] = StudentModel().__dict__
    return StudentModel.from_dict(session.get('student_model', {}))


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/practice')
def practice():
    """Practice page"""
    ensure_student_model()
    return render_template('practice.html')


@app.route('/api/get_shapes', methods=['GET'])
def get_shapes():
    """Get list of available shapes from ontology"""
    try:
        shapes = ontology.get_all_shape_names()
        return jsonify({'shapes': shapes})
    except Exception as e:
        print(f" Error getting shapes: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/api/get_problem', methods=['POST'])
def get_problem():
    """Generate a new problem"""
    try:
        data = request.json
        shape = data.get('shape')
        difficulty = data.get('difficulty', 'Beginner')
        
        problem = problem_generator.generate_problem(shape, difficulty)
        
        if not problem:
            return jsonify({'error': 'Could not generate problem'}), 400
        
        session['current_problem'] = problem
        session['hint_level'] = 0
        session['last_wrong_answer'] = None
        
        return jsonify(problem)
    except Exception as e:
        print(f" Error generating problem: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/api/submit_answer', methods=['POST'])
def submit_answer():
    
    try:
        data = request.json
        student_answer = float(data.get('answer'))
        
        current_problem = session.get('current_problem')
        student_model = ensure_student_model()
        
        if not current_problem:
            return jsonify({'error': 'No active problem'}), 400
        
        is_correct = assessment_engine.check_answer(
            student_answer,
            current_problem['correct_answer'],
            current_problem
        )
        
        student_model.record_attempt(current_problem['shape'], is_correct)
        
        if not is_correct:
            session['last_wrong_answer'] = student_answer
        
        difficulty_increased = False
        new_difficulty = None
        
        if student_model.should_increase_difficulty():
            new_difficulty = student_model.increase_difficulty()
            difficulty_increased = True
        
        # Generate feedback, misconception message, and solution
        if is_correct:
            feedback = "🎉 Excellent work! That's correct!"
            misconception = None
            solution = None
        else:
            # Detect misconception
            error = assessment_engine.detect_common_error(
                student_answer, 
                current_problem['correct_answer'], 
                current_problem
            )
            
            if error:
                # Show misconception message prominently
                misconception = f"<div class='misconception-alert'>{error['message']}<br><br>{error['explanation']}</div>"
                feedback = "❌ Not quite right."
            else:
                misconception = None
                feedback = "❌ Not quite right. Here's how to solve it:"
            
            # Always generate solution for wrong answers
            solution = assessment_engine.generate_solution(current_problem)
        
        session['student_model'] = student_model.__dict__
        
        return jsonify({
            'is_correct': is_correct,
            'feedback': feedback,
            'misconception': misconception,
            'solution': solution,
            'correct_answer': current_problem['correct_answer'],
            'progress': student_model.get_progress(),
            'difficulty_increased': difficulty_increased,
            'new_difficulty': new_difficulty
        })
    except Exception as e:
        print(f" ERROR in submit_answer: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/api/get_hint', methods=['GET'])
def get_hint():
    """Get progressive hint from ontology"""
    try:
        current_problem = session.get('current_problem')
        hint_level = session.get('hint_level', 0)
        last_wrong_answer = session.get('last_wrong_answer')
        
        if not current_problem:
            return jsonify({'error': 'No active problem'}), 400
        
        hint_level += 1
        session['hint_level'] = hint_level
        
        student_model = ensure_student_model()
        student_model.hints_used += 1
        session['student_model'] = student_model.__dict__
        
        hint = assessment_engine.generate_hint(
            current_problem,
            hint_level,
            last_wrong_answer
        )
        
        return jsonify({
            'hint': hint,
            'hint_level': hint_level
        })
    except Exception as e:
        print(f" Error getting hint: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/api/get_formula', methods=['POST'])
def get_formula():
    """Get formula for a shape"""
    try:
        data = request.json
        shape = data.get('shape')
        
        shape_info = ontology.get_shape_info(shape)
        
        if shape_info:
            return jsonify({'formula': shape_info['formula']})
        else:
            return jsonify({'error': 'Shape not found'}), 404
    except Exception as e:
        print(f" Error getting formula: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/api/get_progress', methods=['GET'])
def get_progress():
    """Get student progress"""
    try:
        student_model = ensure_student_model()
        return jsonify(student_model.get_progress())
    except Exception as e:
        print(f" Error getting progress: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/api/reset_test', methods=['POST'])
def reset_test():
    """Reset the practice test"""
    try:
        session.clear()
        session['student_model'] = StudentModel().__dict__
        
        return jsonify({
            'success': True,
            'message': 'Test reset successfully'
        })
    except Exception as e:
        print(f" Error resetting test: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    print("=" * 60)
    print("Starting GeoTutor Flask Application...")
    print("Open your browser to: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(debug=True, host='127.0.0.1', port=5000)