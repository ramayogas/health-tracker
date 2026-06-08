from flask import Blueprint, render_template, request

profile_bp = Blueprint('profile', __name__, template_folder='templates')

@profile_bp.route('/profile', methods=['GET','POST'])
def profile():
    return render_template('profile.html')

