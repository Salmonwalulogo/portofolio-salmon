from flask import Flask, render_template

app = Flask(__name__)

# Data Proyek - Edit bagian ini sesuka hati nanti
projects = [
    {
        "title": "Website Portofolio 3D",
        "desc": "Portofolio interaktif dengan efek glassmorphism realistis dan animasi tilt 3D yang responsif terhadap gerakan mouse.",
        "tech": ["HTML5", "CSS3", "Vanilla JS", "Flask"],
        "link": "#"
    },
    {
        "title": "Python Automation Bot",
        "desc": "Script otomatisasi cerdas untuk pengolahan data Excel massal dan pelaporan harian menggunakan Pandas & OpenPyXL.",
        "tech": ["Python", "Pandas", "Automation"],
        "link": "#"
    },
    {
        "title": "Sistem Manajemen Database",
        "desc": "Aplikasi web full-stack untuk mengelola inventaris barang real-time dengan fitur CRUD lengkap dan dashboard analitik.",
        "tech": ["Flask", "SQLite", "Bootstrap"],
        "link": "#"
    }
]

@app.route('/')
def home():
    return render_template('index.html', projects=projects, name="Salmon Walu Logo")

if __name__ == '__main__':
    app.run(debug=True)