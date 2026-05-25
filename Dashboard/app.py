from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Status awal lampu (False = Mati, True = Menyala)
status_lampu = {"nyala": False}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/toggle', methods=['POST'])
def toggle_lampu():
    status_lampu["nyala"] = not status_lampu["nyala"]
    return jsonify({"status": status_lampu["nyala"]})

# Rute ini yang akan dipanggil oleh ESP32 untuk mengecek status
@app.route('/status', methods=['GET'])
def cek_status():
    # Mengembalikan 1 jika ON, dan 0 jika OFF agar mudah dibaca ESP32
    return jsonify({"status": 1 if status_lampu["nyala"] else 0})

if __name__ == '__main__':
    # host='0.0.0.0' wajib agar Flask bisa diakses oleh ESP32 via IP Address PC Anda
    app.run(host='0.0.0.0', port=5000, debug=True)