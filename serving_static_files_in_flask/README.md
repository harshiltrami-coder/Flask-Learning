# Serving Static Files in Flask

A simple Python and Flask application that demonstrates how to serve a static ZIP file and make it available for download through a web page.

## Features

- Serve a static file using Flask.
- Provide a ZIP download link through an HTML page.
- Practice connecting frontend templates with a Python backend.

## Technologies Used

- Python
- Flask
- HTML

## Project Structure

```text
serving_static_files_in_flask/
├── static/
│   └── 1.zip
├── template/
│   └── index.html
├── main.py
├── website-preview.webp
├── download-demo.webp
└── README.md
```

## How to Run

From the project folder, install Flask and start the application:

```bash
pip install flask
python main.py
```

Open http://127.0.0.1:8000/ in your browser, or use the local address displayed in the terminal.

Click **Download ZIP** to download the sample file.

## Output Screenshots

### Website Preview

![Flask static file download page](website-preview.webp)

### File Download

![ZIP file download demo](download-demo.webp)

## Learning Outcome

This practical demonstrates how Flask can serve static resources and make files available for users to download directly from a website.

Part of my Flask Learning Journey.
