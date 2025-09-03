from flask import Flask, render_template, redirect, url_for, flash
from forms import ContactForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu clave_secreta'

@app.route('/')
def index():
    return render_template('index.html')
    
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    form = contactForm()
    if form.validate_on_submit():
        flash(f'mensaje enviado por {form.name.data}!')
        return redirect(url_for('index'))
    return render_template('contact.html', form=form)
   