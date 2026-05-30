# main.py  (minimal structure)

from app import create_app
from flask import request, jsonify, send_from_directory
import os
from app.services.parser import extract_structure
from app.services.formatter import format_docx

# ─── 1) Create the Flask app first
app = create_app()

# ─── 2) Constants / folders
UPLOAD_DIR, OUTPUT_DIR = "uploads", "outputs"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ─── 3) Define routes  *after*  app exists
@app.route("/format", methods=["POST"])
def format_document():
    template = request.files.get("template")
    draft    = request.files.get("manuscript")
    if not template or not draft:
        return jsonify(error="Missing file(s)"), 400

    tpl_path  = os.path.join(UPLOAD_DIR, template.filename)
    mans_path = os.path.join(UPLOAD_DIR, draft.filename)
    template.save(tpl_path); draft.save(mans_path)

    parsed      = extract_structure(mans_path)
    output_path = format_docx(tpl_path, parsed)

    return jsonify(download_url=f"/download/{os.path.basename(output_path)}")

@app.route("/format_grant", methods=["POST"])
def format_grant():
    # identical to above, kept separate so front-end can hit /format_grant
    return format_document()

@app.route("/download/<fname>")
def download(fname):
    return send_from_directory(OUTPUT_DIR, fname, as_attachment=True)

# ─── 4) Run dev server
if __name__ == "__main__":
    app.run(port=5001, debug=True)
