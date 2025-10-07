from flask import Flask, render_template, request, redirect, url_for
import json
import os
 
app = Flask(__name__)
DATA_FILE = "projects.json"
 
def load_projects():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []
 
def save_projects(projects):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(projects, f, indent=4)
 
def parse_progress(value):
    try:
        v = int(value)
        return max(0, min(100, v))
    except ValueError:
        return 0
 
# Dashboard
@app.route('/')
def index():
    projects = load_projects()
    return render_template('index.html', projects=projects)
 
# Add Project
@app.route('/add', methods=['GET', 'POST'])
def add_project():
    if request.method == 'POST':
        new_project = {
            "id": request.form.get('id', '').strip(),
            "name": request.form.get('name', '').strip(),
            "developer": request.form.get('developer', '').strip(),
            "complexity": request.form.get('complexity', '').strip(),
            "estimation": request.form.get('estimation', '').strip(),
            "analysis_progress": parse_progress(request.form.get('analysis_progress', 0)),
            "development_progress": parse_progress(request.form.get('development_progress', 0)),
            "testing_progress": parse_progress(request.form.get('testing_progress', 0)),
            "start_date": request.form.get('start_date', '').strip(),
            "end_date": request.form.get('end_date', '').strip(),
            "status": request.form.get('status', '').strip()
        }
        projects = load_projects()
        projects.append(new_project)
        save_projects(projects)
        return redirect(url_for('index'))
    return render_template('add_project.html')
 
# Edit Project
@app.route('/edit/<project_id>', methods=['GET', 'POST'])
def edit_project(project_id):
    projects = load_projects()
    project = next((p for p in projects if p['id'] == project_id), None)
    if not project:
        return redirect(url_for('index'))
 
    if request.method == 'POST':
        project['name'] = request.form.get('name', '').strip()
        project['developer'] = request.form.get('developer', '').strip()
        project['complexity'] = request.form.get('complexity', '').strip()
        project['estimation'] = request.form.get('estimation', '').strip()
        project['analysis_progress'] = parse_progress(request.form.get('analysis_progress', 0))
        project['development_progress'] = parse_progress(request.form.get('development_progress', 0))
        project['testing_progress'] = parse_progress(request.form.get('testing_progress', 0))
        project['start_date'] = request.form.get('start_date', '').strip()
        project['end_date'] = request.form.get('end_date', '').strip()
        project['status'] = request.form.get('status', '').strip()
        save_projects(projects)
        return redirect(url_for('index'))
 
    return render_template('edit_project.html', project=project)
 
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)