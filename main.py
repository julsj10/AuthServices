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
        "http://bleu-ums-zeta.vercel.app/", # ums frontend

        # IMS frontend and services
        "http://bleu-ims-beta.vercel.app",  # ims frontend
        "http://ims-productservices.onrender.com",  # ims products microservice
         
        "http://bleu-stockservices.onrender.com",  # ims stock microservice
          
        "http://ims-restockservices.onrender.com",  # ims restock microservice
         
        "http://ims-recipeservices.onrender.com",  # ims recipe microservice
        
        "http://wasteservices.onrender.com",  # ims waste microservice
        
        "http://ims-blockchain.onrender.com",  # ims blockchain
         

        # OOS frontend and services
        "http:///bleu-oos-rouge.vercel.app",  # oos frontend
        
        "http://delivery-service-6zhu.onrender.com",  # oos delivery microservice
        
        "http://notification-service-vbs9.onrender.com",  # oos notification microservice
           
        "http://ordering-service-8e9d.onrender.com",  # oos ordering microservice
        
        "http://payment-service-nzo0.onrender.com",  # oos payment microservice
         
        "http://blockchain-service-5l6b.onrender.com",  # oos blockchain microservice
           
        "http://concerns-service.onrender.com",  # oos concerns microservice
         
        "http://trackorder-service.onrender.com",  # oos track order microservice
        
        "http://promotion-service-qkxf.onrender.com",  # oos promotion microservice
       


        # POS frontend and services
        "http://bleu-pos-tau.vercel.app",
        
        "http://sales-services.onrender.com",
         
        "http://sessionservices.onrender.com",
         
        "http://discountservices-sfvb.onrender.com",
         
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# run app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", port=4000, host="127.0.0.1", reload=True)