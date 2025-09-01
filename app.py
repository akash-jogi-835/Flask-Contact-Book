# Flask Contact Book with SQLite CRUD
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///contacts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Contact(db.Model):
	id = db.Column(db.Integer, primary_key=True)
	name = db.Column(db.String(100), nullable=False)
	email = db.Column(db.String(100), nullable=False)
	phone = db.Column(db.String(20), nullable=False)

	def __repr__(self):
		return f'<Contact {self.name}>'

# Ensure tables are created on every startup
with app.app_context():
	db.create_all()



@app.route('/')
def index():
	contacts = Contact.query.all()
	return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add_contact():
	if request.method == 'POST':
		name = request.form['name']
		email = request.form['email']
		phone = request.form['phone']
		new_contact = Contact(name=name, email=email, phone=phone)
		db.session.add(new_contact)
		db.session.commit()
		return redirect(url_for('index'))
	return render_template('form.html', contact=None)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_contact(id):
	contact = Contact.query.get_or_404(id)
	if request.method == 'POST':
		contact.name = request.form['name']
		contact.email = request.form['email']
		contact.phone = request.form['phone']
		db.session.commit()
		return redirect(url_for('index'))
	return render_template('form.html', contact=contact)

@app.route('/delete/<int:id>')
def delete_contact(id):
	contact = Contact.query.get_or_404(id)
	db.session.delete(contact)
	db.session.commit()
	return redirect(url_for('index'))

if __name__ == '__main__':
	app.run(debug=True)
