from fastapi import FastAPI

from project.routers import admin_add_user, admin_delete_user, admin_edit_user, login

app = FastAPI()

app.include_router(login.router)
app.include_router(admin_add_user.router)
# app.include_router(admin_delete_user.router)
# app.include_router(admin_edit_user.router)