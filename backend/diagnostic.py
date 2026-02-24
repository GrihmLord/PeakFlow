import sys
import traceback

print(f"Python Executable: {sys.executable}")
print(f"Python Version: {sys.version}")

try:
    import sqlalchemy
    print(f"SQLAlchemy Version: {sqlalchemy.__version__}")
    print(f"SQLAlchemy File: {sqlalchemy.__file__}")
    from sqlalchemy.orm import DeclarativeBase
    print("DeclarativeBase imported successfully")
except Exception as e:
    print(f"\nERROR during SQLAlchemy import: {e}")
    traceback.print_exc()

try:
    import database
    print("\nDatabase module imported successfully")
except Exception as e:
    print(f"\nERROR during database import: {e}")
    traceback.print_exc()

try:
    import models
    print("\nModels module imported successfully")
except Exception as e:
    print(f"\nERROR during models import: {e}")
    traceback.print_exc()
