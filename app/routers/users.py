from fastapi import APIRouter
from app.schemas import UserCreate, UserResponse
from app.exceptions import CustomExceptionA, CustomExceptionB

router = APIRouter(prefix="/users", tags=["users"])

users_db: dict[int, dict] = {}
user_id_counter = 1


@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate):
    global user_id_counter
    
    for existing_user in users_db.values():
        if existing_user["username"] == user.username:
            raise CustomExceptionA(message=f"User with username '{user.username}' already exists")
    
    user_data = user.model_dump()
    user_data["id"] = user_id_counter
    users_db[user_id_counter] = user_data
    user_id_counter += 1
    
    return UserResponse(**user_data)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    if user_id not in users_db:
        raise CustomExceptionB(message=f"User with id {user_id} not found")
    
    return UserResponse(**users_db[user_id])


@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: int):
    if user_id not in users_db:
        raise CustomExceptionB(message=f"User with id {user_id} not found")
    
    del users_db[user_id]
    return None


@router.get("/", response_model=list[UserResponse])
async def list_users():
    return [UserResponse(**user) for user in users_db.values()]