from flask import Flask, render_template, request, redirect, url_for
from models import QueueManager

app = Flask(__name__)

# Initialize the global QueueManager
clinic_queue = QueueManager()

@app.route('/')
def index():
    """
    Dashboard/Home page displaying the current queue and analytics.
    """
    patients = clinic_queue.get_queue()
    total_processed = clinic_queue.get_total_processed()
    return render_template('index.html', patients=patients, total_processed=total_processed)

@app.route('/register', methods=['GET', 'POST'])
def register():
    """
    Registration page with a form to input new patient data.
    """
    if request.method == 'POST':
        name = request.form.get('name')
        patient_id = request.form.get('patient_id')
        if name and patient_id:
            clinic_queue.add_patient(name, patient_id)
            return redirect(url_for('index'))
    return render_template('register.html')

@app.route('/process', methods=['POST'])
def process():
    """
    Route to process (remove) the next patient in the queue.
    """
    clinic_queue.process_next()
    return redirect(url_for('index'))

@app.route('/reset', methods=['POST'])
def reset():
    """
    Resets the entire queue and processed count.
    """
    global clinic_queue
    clinic_queue = QueueManager()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
