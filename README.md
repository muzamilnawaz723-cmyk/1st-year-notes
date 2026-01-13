git clone https://github.com/muzammilnawaz723-cmyk/1st-year-notes.git
cd 1st-year-notes

````

### 2. Create a Virtual Environment

It's recommended to use a virtual environment to manage dependencies.

```bash
python -m venv venv
source venv/bin/activate  # On Windows: `venv\Scripts\activate`
````

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the Database

```bash
flask shell
>>> from app import db, app
>>> with app.app_context():
...     db.create_all()
...     exit()
```

### 5. Run the Application

```bash
flask run
```

The application will be accessible at `http://127.0.0.1:5000/` in your web browser.

## Project Structure
