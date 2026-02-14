from flask import Flask, request, send_from_directory, render_template
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'C:/flask_upload'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        files = request.files.getlist('files')
        for file in files:
            if file and file.filename:
                relative_path = file.filename  # This includes subfolder info
                save_path = os.path.join(app.config['UPLOAD_FOLDER'], relative_path)
                os.makedirs(os.path.dirname(save_path), exist_ok=True)
                file.save(save_path)

    files = []
    for root, dirs, filenames in os.walk(app.config['UPLOAD_FOLDER']):
        for filename in filenames:
            rel_path = os.path.relpath(os.path.join(root, filename), app.config['UPLOAD_FOLDER'])
            files.append(rel_path)

    return render_template('index.html', files=files)

@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
