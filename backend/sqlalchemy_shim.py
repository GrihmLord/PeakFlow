import sys
import sqlalchemy.orm

# Aggressive SQLAlchemy 2.0 Compatibility Shim
try:
    from sqlalchemy.orm import declarative_base
except ImportError:
    try:
        from sqlalchemy.orm.decl_api import declarative_base
        sqlalchemy.orm.declarative_base = declarative_base
    except ImportError:
        from sqlalchemy.ext.declarative import declarative_base
        sqlalchemy.orm.declarative_base = declarative_base

# Patch sqlalchemy.ext.declarative for extreme backwards compatibility
try:
    import sqlalchemy.ext.declarative
    if not hasattr(sqlalchemy.ext.declarative, 'declarative_base'):
        sqlalchemy.ext.declarative.declarative_base = sqlalchemy.orm.declarative_base
except ImportError:
    import types
    ext_decl = types.ModuleType('sqlalchemy.ext.declarative')
    ext_decl.declarative_base = sqlalchemy.orm.declarative_base
    sys.modules['sqlalchemy.ext.declarative'] = ext_decl
