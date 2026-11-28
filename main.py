from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import text
from sqlalchemy.orm import Session
from .db import get_db
from .security import verify_password, make_token, decode_token
app = FastAPI(title='CRP Order API', version='0.1.0', description='Production backend foundation; deployment pending')
bearer = HTTPBearer(auto_error=False)
@app.get('/health')
def health(db: Session = Depends(get_db)):
    db.execute(text('SELECT 1'))
    return {'status':'ok','database':'connected','deployment':'not-configured'}
@app.post('/auth/login')
def login(payload: dict, db: Session = Depends(get_db)):
    employee_id = str(payload.get('employee_id','')).strip()
    password = str(payload.get('password',''))
    row = db.execute(text('SELECT employee_id, role, password_hash, is_active, must_change_password FROM employees WHERE employee_id=:id'), {'id':employee_id}).mappings().first()
    if not row or not row['is_active'] or not row['password_hash'] or not verify_password(password, row['password_hash']):
        raise HTTPException(status_code=401, detail='Invalid credentials')
    return {'access_token':make_token(row['employee_id'], row['role']), 'token_type':'bearer', 'role':row['role'], 'must_change_password':row['must_change_password']}
def current_user(creds: HTTPAuthorizationCredentials = Depends(bearer)):
    if not creds: raise HTTPException(status_code=401, detail='Authentication required')
    try: return decode_token(creds.credentials)
    except Exception: raise HTTPException(status_code=401, detail='Invalid or expired token')
def require_admin(user=Depends(current_user)):
    if user.get('role') != 'ADMIN': raise HTTPException(status_code=403, detail='Admin only')
    return user
@app.get('/admin/summary')
def summary(user=Depends(require_admin), db: Session=Depends(get_db)):
    counts = {}
    for table in ('employees','customers','products','orders'):
        counts[table] = db.execute(text(f'SELECT count(*) FROM {table}')).scalar_one()
    return counts
@app.get('/me')
def me(user=Depends(current_user)):
    return {'employee_id':user['sub'],'role':user['role']}
