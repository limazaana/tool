from flask import Flask, render_template, request, redirect, url_for
import hashlib
import time

app = Flask(__name__)

# قاعدة بيانات مؤقتة لحفظ التذاكر
tickets_db = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_ticket():
    email = request.form.get('email')
    ticket_number = request.form.get('ticket_number')
    
    if not email or not ticket_number:
        return redirect(url_for('index'))
    
    # إنشاء معرف فريد للتذكرة
    ticket_id = hashlib.md5(f"{email}{ticket_number}{time.time()}".encode()).hexdigest()[:10]
    
    # حفظ بيانات التذكرة
    tickets_db[ticket_id] = {
        'email': email,
        'ticket_number': ticket_number,
        'created_at': time.strftime('%Y-%m-%d %H:%M:%S')
    }
    
    # إنشاء الرابط
    ticket_url = request.url_root + 'ticket/' + ticket_id
    
    return render_template('result.html', 
                         ticket_url=ticket_url,
                         ticket_id=ticket_id,
                         email=email,
                         ticket_number=ticket_number)

@app.route('/ticket/<ticket_id>')
def view_ticket(ticket_id):
    ticket = tickets_db.get(ticket_id)
    
    if not ticket:
        return render_template('error.html', message='التذكرة غير موجودة')
    
    return render_template('ticket.html', 
                         ticket_id=ticket_id,
                         ticket=ticket)

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
