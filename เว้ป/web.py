from flask import Flask, render_template

app = Flask(__name__)

# หน้าแรก (Home Page)
@app.route('/')
def home():
    # จะดึงไฟล์ index.html จากโฟลเดอร์ templates มาแสดง
    return render_template('index.html')

# หน้าชำระเงิน (คลิกปุ่มแล้วจะมาหน้านี้)
@app.route('/payment')
def payment():
    # จะดึงไฟล์ payment.html จากโฟลเดอร์ templates มาแสดง
    return render_template('payment.html')

if __name__ == '__main__':
    # เปิดระบบให้รันพร้อมรับคนเข้าดู 24 ชม. หากอยู่บน network นอกรอบด้วย host='0.0.0.0'
    app.run(host='0.0.0.0', port=5000, debug=True)
