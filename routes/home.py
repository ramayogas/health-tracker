from flask import Blueprint, render_template, request
from utils.calc import count_bmi

home_bp = Blueprint('home', __name__, template_folder='templates')

@home_bp.route('/home', methods=['GET','POST'])
def home():
    result_bmi = {}
    
    if request.method == 'POST':
        mass = float(request.form.get("mass"))
        height = float(request.form.get("height"))
        
        bmi = round(count_bmi(mass, height), 2)
        
        result_bmi["bmi"] = bmi
        
    #end if
    return render_template('home.html', result=result_bmi)

