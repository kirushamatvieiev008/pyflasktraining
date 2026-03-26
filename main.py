from flask import Flask, url_for, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///articles.db'
db = SQLAlchemy(app)

class Comments(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(20), nullable=False)
    title = db.Column(db.String(20), nullable=False)
    message = db.Column(db.Text, nullable=False)
    years = db.Column(db.Integer, nullable=False)
    date = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    
    def __repr__(self):
        return '<Article %r>' % self.id

@app.route('/')
def index():
    return render_template('index.html')
    

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)