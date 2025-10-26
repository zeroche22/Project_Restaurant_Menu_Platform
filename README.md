# Restaurant Menu Platform(like experenza)

## Order

We need a web platform where people can browse menus of different restaurants.  
Each restaurant will have its own page with:
- Name, description, contact info
- Menu divided into categories (e.g., Appetizers, Main Courses, Desserts)

Users should be able to:
- View restaurants and menus
- Click on a dish to see its details (description + ingredients)
- Add dishes to **Favorites** and see them later (filter by restaurant or see all)
- Make **Orders** from selected dishes and see their order history
- Have a profile where they can update personal info

Admins:
- **Super Admin**: full access to everything
- **Restaurant Admin**: manage only their own restaurant (update info, add/edit/delete dishes and categories)

Also, we need an **About Us** page with info about the platform.

## 🔹 REST API Endpoints

### 1. Restaurants

| Endpoint | Request | Usage | Response Body |
|----------|---------|-------|---------------|
| `/restaurants` | GET | List all restaurants | ```json [ { "id": "...", "name": "...", "cuisine": "...", "description": "...", "contact": "..." } ]``` |
| `/restaurants/{id}` | GET | Get details of a restaurant | ```json { "id": "...", "name": "...", "cuisine": "...", "description": "...", "contact": "...", "menu": [ { "id": "...", "name": "...", "category": "...", "price": "..." } ] }``` |
| `/restaurants/{id}/menu` | GET | Get menu of a restaurant | ```json [ { "id": "...", "name": "...", "category": "...", "price": "..." } ]``` |

---

### 2. Dishes

| Endpoint | Request | Usage | Response Body |
|----------|---------|-------|---------------|
| `/dishes/{id}` | GET | Get details of a dish | ```json { "id": "...", "name": "...", "description": "...", "ingredients": ["..."], "price": "...", "category": "...", "restaurant_id": "..." }``` |

---

### 3. Favorites

| Endpoint | Request | Usage | Response Body |
|----------|---------|-------|---------------|
| `/favorites` | GET | List all favorite dishes | ```json [ { "dish_id": "...", "name": "...", "restaurant": "..." } ]``` |
| `/favorites/{dish_id}` | POST | Add dish to favorites | ```json { "dish_id": "..." }``` |
| `/favorites/{dish_id}` | DELETE | Remove dish from favorites | ```json { "dish_id": "..." }``` |

---

### 4. Orders

| Endpoint | Request | Usage | Response Body |
|----------|---------|-------|---------------|
| `/orders` | POST | Create a new order | ```json { "id": "...", "dishes": ["..."], "status": "...", "created_at": "..." }``` |
| `/orders` | GET | List all orders | ```json [ { "id": "...", "dishes": ["..."], "status": "...", "created_at": "..." } ]``` |
| `/orders/{id}` | GET | Get details of an order | ```json { "id": "...", "dishes": ["..."], "status": "...", "created_at": "..." }``` |

### database schema:

![Database Schema](images/diag1.png)

# To run project:
```bash
   python manage.py runserver
```
## To run tests
```bash
   pytest
```
