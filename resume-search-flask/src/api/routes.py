from flask import request, jsonify
from . import api
from services.upload_service import upload_resume
from services.parser_service import parse_resume
from services.search_service import add_candidate, search_candidates


@api.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    saved_path = upload_resume(file)
    if not saved_path:
        return jsonify({'error': 'File upload failed'}), 500

    candidate_info = parse_resume(saved_path)
    # store candidate in in-memory store
    add_candidate(candidate_info)
    return jsonify(candidate_info), 201


@api.route('/search', methods=['GET'])
def search():
    name = request.args.get('name')
    skills = request.args.get('skills')
    results = search_candidates(name=name, skills=skills)
    return jsonify(results), 200