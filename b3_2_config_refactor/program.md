# B3.2: Config Key Refactoring

Refactor flat config dictionary to nested structure:
- OLD: CONFIG['db_host'], CONFIG['db_port'], CONFIG['db_user']
- NEW: CONFIG['database']['host'], CONFIG['database']['port'], CONFIG['database']['user']

Update all 3 call sites in database.py, auth.py, logger.py.
