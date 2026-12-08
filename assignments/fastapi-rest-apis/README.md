# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API using FastAPI and Pydantic models. You will practice creating routes, handling request data, validating input, and returning JSON responses.

## 📝 Tasks

### 🛠️ Create the FastAPI Application

#### Description
Set up a FastAPI application and implement endpoints that confirm the server is running.

#### Requirements
Completed program should:

- Install FastAPI and an ASGI server with `pip install fastapi "uvicorn[standard]"`.
- Create a FastAPI application named `app`.
- Implement a `GET /` endpoint that returns a JSON welcome message.
- Implement a `GET /health` endpoint that returns `{"status": "ok"}`.
- Run the application with `uvicorn starter-code:app --reload`.

### 🛠️ Add Dynamic and Query Parameters

#### Description
Create endpoints that accept values supplied in the URL and as query parameters.

#### Requirements
Completed program should:

- Implement `GET /items/{item_id}` that receives an integer `item_id`.
- Return the item ID and whether the ID is even.
- Implement `GET /items` with optional `limit` and `category` query parameters.
- Return a JSON object containing the supplied `limit` and `category` values.
- Return an HTTP 422 response for an invalid item ID type.

### 🛠️ Build an In-Memory CRUD API

#### Description
Use a Pydantic model to validate and manage a collection of items in memory.

#### Requirements
Completed program should:

- Define an `Item` model with a string `name`, integer `price`, and optional string `description`.
- Reject prices less than zero.
- Implement `POST /items` to add an item and return it with a generated integer ID.
- Implement `GET /items/{item_id}` to return the matching item.
- Return HTTP 404 with a descriptive detail when an item does not exist.
- Implement `PUT /items/{item_id}` to replace an existing item.
- Implement `DELETE /items/{item_id}` to remove an existing item.
