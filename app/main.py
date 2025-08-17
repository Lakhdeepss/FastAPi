from fastapi import FastAPI
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .routes import posts, users, auth,votes
from fastapi.middleware.cors import CORSMiddleware

# models.Base.metadata.create_all(bind=database.engine)
app = FastAPI()

while True:
    try:
        conn=psycopg2.connect(host='localhost',database='FastApi',user='postgres',password='Saggu@123')
        cursor=conn.cursor(cursor_factory=RealDictCursor)
        print("Database connection successful")
        break
    except Exception as error:  
        print("Database connection failed")
        print("Error:", error)
        time.sleep(2)

origins=["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(votes.router)


@app.get("/")
def root():
    return {"message": "Hello World"}