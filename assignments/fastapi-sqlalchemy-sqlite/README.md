# 📘 Assignment: Persistent Data with SQLite and SQLAlchemy

## 🎯 Objective

Extend a FastAPI application with a SQLite database using SQLAlchemy 2.0. You will build persistent CRUD endpoints and verify that records survive a server restart.

## 📝 Tasks

### 🛠️ Configure SQLite and SQLAlchemy

#### Description
Set up the database connection, define the SQLAlchemy model for items, and provide a database session to API routes.

#### Requirements
Completed program should:

- Install FastAPI, Uvicorn, and SQLAlchemy with `pip install fastapi "uvicorn[standard]" sqlalchemy`.
- Connect to a SQLite database using `sqlite:///./items.db`.
- Define an `ItemRecord` model with an integer primary key, a name, and a non-negative quantity.
- Create the database table when the application starts.
- Provide a request-scoped database session and close it after each request.

### 🛠️ Implement Create and Read Endpoints

#### Description
Replace in-memory storage with database queries for creating and retrieving items.

#### Requirements
Completed program should:

- Define a Pydantic request model that requires a non-empty name and a quantity greater than or equal to zero.
- Implement `POST /items` to create an item, commit it, and return its generated ID.
- Implement `GET /items` to return all saved items.
- Implement `GET /items/{item_id}` to return one item or HTTP 404 if it does not exist.

### 🛠️ Add Update, Delete, and Persistence Checks

#### Description
Complete the CRUD API and confirm the database, rather than process memory, stores the items.

#### Requirements
Completed program should:

- Implement `PUT /items/{item_id}` to update an existing item or return HTTP 404.
- Implement `DELETE /items/{item_id}` to delete an existing item or return HTTP 404.
- Commit database changes after creating, updating, and deleting records.
- Start the application with `uvicorn starter-code:app --reload`.
- Create an item, restart the server, and confirm the item is still available.
