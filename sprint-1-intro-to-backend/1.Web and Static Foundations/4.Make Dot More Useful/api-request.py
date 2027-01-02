from flask import Flask, request, redirect, render_template_string
import csv, datetime
app = Flask(__name__)

@app.route('/contact', methods=['POST'])
def contact():
    name  = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    msg   = request.form.get('message', '').strip()
    if not (name and phone and msg):
        return 'All fields required', 400
    with open('contacts.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([datetime.datetime.utcnow(), name, phone, msg])
    return redirect('/thank-you')

if __name__ == '__main__':
    app.run(debug=True)