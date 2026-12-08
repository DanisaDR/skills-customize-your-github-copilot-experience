from fastapi import Depends, FastAPI, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import CheckConstraint, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker


DATABASE_URL = "sqlite:///./items.db"
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class ItemRecord(Base):
    __tablename__ = "items"
    __table_args__ = (
        CheckConstraint("quantity >= 0", name="check_item_quantity_nonnegative"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    quantity: Mapped[int] = mapped_column(nullable=False)


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    quantity: int = Field(ge=0)


class ItemRead(BaseModel):
    id: int
    name: str
    quantity: int

    model_config = ConfigDict(from_attributes=True)


Base.metadata.create_all(bind=engine)
app = FastAPI(title="Persistent Items API")


def get_session():
    with SessionLocal() as session:
        yield session


@app.post("/items", response_model=ItemRead, status_code=201)
def create_item(item: ItemCreate, session: Session = Depends(get_session)):
    # TODO: Create an ItemRecord, add it to the session, commit, refresh, and return it.
    raise NotImplementedError


@app.get("/items", response_model=list[ItemRead])
def list_items(session: Session = Depends(get_session)):
    # TODO: Query and return all ItemRecord rows.
    raise NotImplementedError


@app.get("/items/{item_id}", response_model=ItemRead)
def get_item(item_id: int, session: Session = Depends(get_session)):
    # TODO: Find the record by ID or raise HTTPException with status code 404.
    raise NotImplementedError


@app.put("/items/{item_id}", response_model=ItemRead)
def update_item(
    item_id: int,
    item: ItemCreate,
    session: Session = Depends(get_session),
):
    # TODO: Update the record by ID, commit the change, and return it.
    raise NotImplementedError


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int, session: Session = Depends(get_session)):
    # TODO: Delete the record by ID and commit, or raise HTTPException with status code 404.
    raise NotImplementedError
