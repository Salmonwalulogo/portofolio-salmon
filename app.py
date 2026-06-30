import os
from flask import Flask, render_template, send_from_directory

app = Flask(__name__, 
            static_folder='static', 
            static_url_path='/static',
            template_folder='templates')

@app.route('/')
def home():
    # Cek apakah file profil ada sebelum dirender
    profile_path = os.path.join(app.static_folder, 'profile.jpg')
    if not os.path.exists(profile_path):
        return f"ERROR: File profile.jpg tidak ditemukan di folder static! Path: {profile_path}", 404
    return render_template('index.html')

# Tambahkan route health check khusus Render
@app.route('/healthz')
def health_check():
    return 'OK', 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
