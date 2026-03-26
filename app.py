import json, os, io
from flask import Flask, render_template, request, send_file, send_from_directory
from docx import Document

app = Flask(__name__)
ASSETS_DIR = os.path.join(os.getcwd(), 'assets')

def replace_text(p, data_map):
    for key, value in data_map.items():
        tag = f"{{{{{key}}}}}"
        if tag in p.text:
            for run in p.runs:
                if tag in run.text:
                    run.text = run.text.replace(tag, str(value))

@app.route('/assets/<path:filename>')
def serve_assets(filename):
    return send_from_directory(ASSETS_DIR, filename)

@app.route('/')
def index():
    files = ['questions', 'ver', 'desc', 'terms', 'guide', 'info']
    data = {}
    for f in files:
        with open(f"{f}.json", 'r', encoding='utf-8') as j:
            data[f if f != 'guide' else 'guides'] = json.load(j)
    return render_template('index.html', **data)

@app.route('/sw.js')
def serve_sw():
    return send_from_directory('static', 'sw.js')

@app.route('/manifest.json')
def serve_manifest():
    return send_from_directory('static', 'manifest.json')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.form.to_dict()
    doc = Document('default_Laporan.docx')
    
    all_paras = list(doc.paragraphs)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                all_paras.extend(cell.paragraphs)
    
    for p in all_paras:
        replace_text(p, data)

    bio = io.BytesIO()
    doc.save(bio)
    bio.seek(0)
    return send_file(bio, as_attachment=True, download_name=f"Laporan_{data.get('nama','PKL')}.docx")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
