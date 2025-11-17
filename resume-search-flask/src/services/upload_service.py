import os
from flask import current_app
from werkzeug.utils import secure_filename


def upload_resume(file):
    if not file:
        return None

    filename = secure_filename(file.filename)
    if not allowed_file(filename):
        return None

    upload_folder = current_app.config.get('UPLOAD_FOLDER', 'uploads')
    os.makedirs(upload_folder, exist_ok=True)
    file_path = os.path.join(upload_folder, filename)
    file.save(file_path)

    return file_path


def allowed_file(filename):
    ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS