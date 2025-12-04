from app import create_app, db

# Create app instance
app = create_app()
# CLI command to initialize database
@app.cli.command()
def init_db():
    """Initialize the database."""
    db.create_all()
    print('Database initialized.')

if __name__ == '__main__':
    app.run(debug=True)