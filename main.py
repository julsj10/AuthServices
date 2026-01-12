from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os

# routers
from routers import users
from routers import auth

app = FastAPI(title="Retail Auth Microservice")

# include routers
app.include_router(auth.router, prefix='/auth', tags=['auth'])
app.include_router(users.router, prefix='/users', tags=['users'])

# Mount static files for uploads
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# CORS setup to allow frontend and backend 
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://bleu-ums-zeta.vercel.app", # ums frontend

        # IMS frontend and services
        "https://bleu-ims-beta.vercel.app",  # ims frontend
        "https://ims-productservices.onrender.com",  # ims products microservice
        "https://bleu-stockservices.onrender.com",  # ims stock microservice
        "https://ims-restockservices.onrender.com",  # ims restock microservice 
        "https://ims-recipeservices.onrender.com",  # ims recipe microservice 
        "https://bleu-wasteservices.onrender.com",  # ims waste microservice  
        "https://ims-blockchain.onrender.com",  # ims blockchain
         
        # OOS frontend and services
        "https://bleu-oos-rouge.vercel.app",  # oos frontend
        "https://delivery-service-6zhu.onrender.com",  # oos delivery microservice
        "https://notification-service-vbs9.onrender.com",  # oos notification microservice     
        "https://ordering-service-8e9d.onrender.com",  # oos ordering microservice  
        "https://payment-service-nzo0.onrender.com",  # oos payment microservice
        "https://blockchain-service-5l6b.onrender.com",  # oos blockchain microservice  
        "https://concerns-service.onrender.com",  # oos concerns microservice
        "https://trackorder-service.onrender.com",  # oos track order microservice
        "https://promotion-service-qkxf.onrender.com",  # oos promotion microservice
       
        # POS frontend and services
        "https://bleu-pos-tau.vercel.app", # pos frontend
        "https://sales-services.onrender.com",  # pos sales microservice
        "https://sessionservices.onrender.com", # pos session microservice
        "https://discountservices-sfvb.onrender.com", # pos discount microservice
        "https://wasteservices.onrender.com", # pos waste microservice
        "https://notificationservice-1jp5.onrender.com", # pos notification microservice
        "https://receiptservices.onrender.com", # pos receipt microservice
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# run app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", port=4000, host="127.0.0.1", reload=True)