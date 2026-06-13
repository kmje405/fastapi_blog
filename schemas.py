from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from database import Base

# ============================================================================
# Mark: User Schemas
# ============================================================================


class UserBase(BaseModel):
    """Fields shared across user schemas."""

    username: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=120)


class UserCreate(UserBase):
    """Request body for creating a user."""

    password: str = Field(min_length=8)


class UserUpdate(BaseModel):
    """Request body for updating a user."""

    username: str | None = Field(default=None, min_length=1, max_length=50)
    email: EmailStr | None = None


class Token(BaseModel):
    access_token: str
    token_type: str


class UserPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    image_file: str | None
    image_path: str


class UserPrivate(UserPublic):
    email: EmailStr


# ============================================================================
# Mark: Post Schemas
# ============================================================================


class PostBase(BaseModel):
    """Fields shared across post schemas."""

    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)


class PostCreate(PostBase):
    """Request body for creating a post."""

    pass


class PostUpdate(BaseModel):
    """Request body for updating a post."""

    title: str | None = Field(default=None, min_length=1, max_length=100)
    content: str | None = Field(default=None, min_length=1)


class PostResponse(PostBase):
    """Response returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    date_posted: datetime
    author: UserPublic


class PaginatedPostsResponse(BaseModel):
    posts: list[PostResponse]
    total: int
    skip: int
    limit: int
    has_more: bool
