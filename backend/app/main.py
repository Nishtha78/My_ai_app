from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
from app.routers import auth, workouts, youtube, training
from app.database import engine, Base

security = HTTPBearer()

app = FastAPI(
    title="FitAI Backend",
    version="1.0.0",
    swagger_ui_parameters={"persistAuthorization": True}
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth.router,     prefix="/auth",     tags=["auth"])
app.include_router(workouts.router, prefix="/workouts", tags=["workouts"])
app.include_router(youtube.router,  prefix="/youtube",  tags=["youtube"])
app.include_router(training.router, prefix="/training", tags=["training"])

@app.get("/health")
async def health():
    return {"status": "ok"}
