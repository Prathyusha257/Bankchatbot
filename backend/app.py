# backend/app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from doc_load import DocLoad
from pathlib import Path

app = Flask(__name__)
CORS(app)  # Enable CORS for communication with React frontend
loadDocs = DocLoad()

@app.route('/query', methods=['POST'])
def handle_query():
    data = request.get_json()
    query = data.get('query', '')
    answer = loadDocs.getResponse(query)
    response = f"{answer}"
    return jsonify({'response': response})

if __name__ == '__main__':

    dataStorePath = "C:/dev/backup/Kaushik-Projects/bank-docs/sbi"
    print("Loading bank documents....")
    folder_path = Path(dataStorePath)  # Replace with your folder path

    # Get all file paths (including subfolders)
    file_paths = list(folder_path.rglob("*"))  # "*" matches all files

    # Filter only files (exclude directories)
    file_paths = [p for p in file_paths if p.is_file()]

    # Print all file paths
    for path in file_paths:
        print("Loading  ", path)
        loadDocs.load_documents(path)
        print("Loading done  ", path)

    print("All documents loaded successfully!")
    # app.run(debug=True)
    app.run(debug=False)
