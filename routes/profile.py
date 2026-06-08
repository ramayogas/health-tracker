from flask import Blueprint, render_template, request, session

profile_bp = Blueprint('profile', __name__, template_folder='templates')

@profile_bp.route('/profile', methods=['GET','POST'])
def profile():
    
    data = {}
    if request.method == 'POST':
        session['name'] = request.form.get('name')
        session['age'] = request.form.get('age')
        session['height'] = request.form.get('height')
        session['mass'] = request.form.get('mass')
    
    return render_template(
        'profile.html', 
        data=data
    )

