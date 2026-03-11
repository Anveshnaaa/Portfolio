from flask import Flask, render_template, request, jsonify, send_file
import os
from data import PROJECTS, SKILLS, BLOG_POSTS
from config import Config
from utils import log_contact_submission, validate_contact_data

app = Flask(__name__)
app.config.from_object(Config)

@app.route('/')
def index():
    return render_template('index.html', projects=PROJECTS, skills=SKILLS)

@app.route('/project/<int:project_id>')
def project_detail(project_id):
    if project_id < 0 or project_id >= len(PROJECTS):
        return "Project not found", 404
    return render_template('project_detail.html', project=PROJECTS[project_id])

@app.route('/contact', methods=['POST'])
def handle_contact():
    data = request.get_json()
    
    # validate
    valid, msg = validate_contact_data(data)
    if not valid:
        return jsonify({'success': False, 'message': msg}), 400
    
    # log submission
    try:
        log_contact_submission(data, app.config['LOG_DIR'])
        return jsonify({'success': True, 'message': 'Message received successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/blog')
def blog():
    return render_template('blog.html', posts=BLOG_POSTS)

@app.route('/resume')
def get_resume():
    if os.path.exists(app.config['RESUME_PATH']):
        return send_file(app.config['RESUME_PATH'], as_attachment=True)
    return "Resume not found. Please add resume.pdf to the static folder.", 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
