from flask import Blueprint, render_template, request, session
from utils.calc import calculate_age, calculate_bmi

resume_bp = Blueprint('resume', __name__, template_folder='templates')

@resume_bp.route('/resume', methods=['GET','POST'])
def resume():
    if request.method == 'POST':
        mass = float(session.get('mass'))
        height = float(session.get('height'))
        age = calculate_age(session.get('age'))
        bmi = calculate_bmi(mass, height)
    return render_template(
        'resume.html', 
        bmi=bmi, 
        age=age
    )
