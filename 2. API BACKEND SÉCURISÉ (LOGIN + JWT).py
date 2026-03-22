from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer
import sqlite3, jwt, datetime

app = FastAPI()
security = HTTPBearer()

SECRET = "supersecretkey"

def query_db(q):
    conn = sqlite3.connect("network.db")
    cur = conn.cursor()
    cur.execute(q)
    data = cur.fetchall()
    conn.close()
    return data

def verify_token(token):
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except:
        raise HTTPException(status_code=403, detail="Token invalide")

@app.post("/login")
def login(username: str, password: str):
    if username == "admin" and password == "admin123":
        token = jwt.encode(
            {"user": username, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=5)},
            SECRET,
            algorithm="HS256"
        )
        return {"token": token}
    raise HTTPException(status_code=401, detail="Login incorrect")

@app.get("/traffic")
def traffic(token=Depends(security)):
    verify_token(token.credentials)

    data = query_db("""
        SELECT ip, hostname, mac, SUM(mb)
        FROM traffic
        GROUP BY ip
        ORDER BY SUM(mb) DESC
    """)

    return [
        {"ip": r[0], "hostname": r[1], "mac": r[2], "mb": r[3]}
        for r in data
    ]

@app.get("/stats")
def stats(token=Depends(security)):
    verify_token(token.credentials)

    data = query_db("""
        SELECT strftime('%H', timestamp), SUM(mb)
        FROM traffic
        GROUP BY 1
    """)

    return [{"hour": r[0], "mb": r[1]} for r in data]
