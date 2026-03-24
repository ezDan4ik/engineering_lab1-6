from flask import Flask, render_template, redirect, url_for, request, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-prod')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///band.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Fix for Heroku postgres URL
if app.config['SQLALCHEMY_DATABASE_URI'].startswith('postgres://'):
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config['SQLALCHEMY_DATABASE_URI'].replace('postgres://', 'postgresql://', 1)

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Album(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text, nullable=False)
    cover_url = db.Column(db.String(500), default='')
    genre = db.Column(db.String(100), default='')
    tracklist = db.Column(db.Text, default='')  # newline-separated

    def get_tracks(self):
        if self.tracklist:
            return [t.strip() for t in self.tracklist.split('\n') if t.strip()]
        return []


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('user_id'):
            flash('Будь ласка, увійдіть в систему.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


def init_db():
    db.create_all()
    # Create default admin if not exists
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
    # Create sample albums if none
    if Album.query.count() == 0:
        albums = [
            Album(
                title='Темна Сторона Душі',
                year=2019,
                genre='Alternative Rock',
                description='Дебютний альбом гурту "Темний Горизонт". Пронизливі рифи та ліричні тексти про внутрішні конфлікти людської душі.',
                cover_url='https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=400&q=80',
                tracklist='Пролог\nТемрява всередині\nКрик у пустоту\nМіж двох вогнів\nЕпілог світла'
            ),
            Album(
                title='Горизонт Подій',
                year=2021,
                genre='Post-Rock',
                description='Другий студійний альбом. Більш зрілий звук, складніші аранжування та тексти про пошук сенсу в хаотичному світі.',
                cover_url='https://images.unsplash.com/photo-1511379938547-c1f69419868d?w=400&q=80',
                tracklist='Сингулярність\nЧорна діра\nПозамежне\nЗірковий пил\nНова зоря\nВічність'
            ),
            Album(
                title='Відлуння Часу',
                year=2023,
                genre='Dark Rock',
                description='Найновіший альбом гурту. Синтез електроніки та важкого гітарного звуку. Роздуми про минуле, теперішнє та майбутнє.',
                cover_url='https://images.unsplash.com/photo-1470225620780-dba8ba36b745?w=400&q=80',
                tracklist='Тіні минулого\nНинішній момент\nМайбутнє туманне\nПетля часу\nВихід із циклу\nВідлуння\nФінал'
            ),
        ]
        db.session.add_all(albums)
        db.session.commit()


# ── ROUTES ──────────────────────────────────────────────────

@app.route('/')
def index():
    albums = Album.query.order_by(Album.year.desc()).limit(3).all()
    return render_template('index.html', albums=albums)


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/history')
def history():
    return render_template('history.html')


@app.route('/albums')
def albums():
    all_albums = Album.query.order_by(Album.year.desc()).all()
    return render_template('albums.html', albums=all_albums)


@app.route('/album/<int:album_id>')
def album_detail(album_id):
    album = Album.query.get_or_404(album_id)
    return render_template('album_detail.html', album=album)


@app.route('/album/new', methods=['GET', 'POST'])
@login_required
def album_new():
    if request.method == 'POST':
        album = Album(
            title=request.form['title'],
            year=int(request.form['year']),
            genre=request.form['genre'],
            description=request.form['description'],
            cover_url=request.form['cover_url'],
            tracklist=request.form['tracklist']
        )
        db.session.add(album)
        db.session.commit()
        flash('Альбом успішно додано!', 'success')
        return redirect(url_for('album_detail', album_id=album.id))
    return render_template('album_form.html', album=None, action='Додати')


@app.route('/album/<int:album_id>/edit', methods=['GET', 'POST'])
@login_required
def album_edit(album_id):
    album = Album.query.get_or_404(album_id)
    if request.method == 'POST':
        album.title = request.form['title']
        album.year = int(request.form['year'])
        album.genre = request.form['genre']
        album.description = request.form['description']
        album.cover_url = request.form['cover_url']
        album.tracklist = request.form['tracklist']
        db.session.commit()
        flash('Альбом успішно оновлено!', 'success')
        return redirect(url_for('album_detail', album_id=album.id))
    return render_template('album_form.html', album=album, action='Редагувати')


@app.route('/album/<int:album_id>/delete', methods=['POST'])
@login_required
def album_delete(album_id):
    album = Album.query.get_or_404(album_id)
    db.session.delete(album)
    db.session.commit()
    flash('Альбом видалено.', 'info')
    return redirect(url_for('albums'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('user_id'):
        return redirect(url_for('index'))
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and user.check_password(request.form['password']):
            session['user_id'] = user.id
            session['username'] = user.username
            flash(f'Вітаємо, {user.username}!', 'success')
            return redirect(url_for('index'))
        flash('Невірний логін або пароль.', 'danger')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('Ви вийшли з системи.', 'info')
    return redirect(url_for('index'))


if __name__ == '__main__':
    with app.app_context():
        init_db()
    app.run(debug=True)
