from pydantic import BaseModel
from typing import Optional


class SignUpModel(BaseModel):
    id: Optional[int]
    username: str
    email: str
    password: str
    is_staff: Optional[bool]
    is_active: Optional[bool]

    class Config:
        from_attributes = True
        json_schema_extra = {
            'example': {
                'username': 'diyorbek',
                'email': 'admin@admin.com',
                'password': '<PASSWORD>',
                'is_staff': False,
                'is_active': False
            }
        }