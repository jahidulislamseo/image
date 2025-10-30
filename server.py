
from flask import Flask, send_file
import subprocess
import threading

app = Flask(__name__)

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/app')
def redirect_to_app():
    return """
    <html>
    <head>
        <meta http-equiv="refresh" content="0; url=http://0.0.0.0:5000" />
    </head>
    <body>
        <p>Redirecting to Image Converter...</p>
    </body>
    </html>
    """

if __name__ == '__main__':
    # Start Streamlit in a separate thread
    def run_streamlit():
        subprocess.run(['streamlit', 'run', 'app.py', '--server.port', '5000'])
    
    streamlit_thread = threading.Thread(target=run_streamlit, daemon=True)
    streamlit_thread.start()
    
    # Start Flask server
    app.run(host='0.0.0.0', port=8080, debug=False)
