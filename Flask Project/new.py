#Importing
from flask import Flask, render_template, request
import os

#Interaction with Flask
web = Flask(__name__)

picFolder = os.path.join('static1')
web.config['UPLOAD_FOLDER'] = picFolder

#Mapping
@web.route('/')
@web.route('/register')


#Inputs
def homepage():
    return render_template('register.html')

#Mapping  Second page

@web.route('/second')
def second():
    pic = os.path.join(web.config['UPLOAD_FOLDER'], 'pic.jpg')

    return render_template('second.html', pic=pic)

#second method return render_template('second.html')

#Confirmation page mapping

@web.route("/confirmation", methods=['POST', 'GET'])   

#Inputs
def register():
    if request.method == 'POST':
        n = request.form.get('name')
        c = request.form.get('city')
        p = request.form.get('phone_number')
        return render_template('confirm.html', name=n, city=c, phone_number=p)

#Main
if __name__ == '__main__':
    web.run(debug=True, use_reloader=False)
