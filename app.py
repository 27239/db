from flask import Flask, request, send_from_directory,render_template_string,render_template

import os

app = Flask(__name__)
UPLOAD_FOLDER = 'C:/flask_upload'
app.config['UPLOAD_FOLDER']= UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['file']
        if file.filename != '':
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], file.filename))

    files = os.listdir(app.config['UPLOAD_FOLDER'])
    return render_template('index.html',files=files)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)
        



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
