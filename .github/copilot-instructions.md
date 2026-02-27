**Repository Overview**
- **What:** Small FastAPI service that stores products and computes a final price from `cost` and `margin`.
- **Primary files:** `pricing-api/main.py`, `pricing-api/routes.py`, `pricing-api/services.py`, `pricing-api/models.py`, `pricing-api/schemas.py`, `pricing-api/database.py`.

**Architecture & Data Flow**
- **Web layer (routes):** `pricing-api/routes.py` exposes endpoints. Routes are intentionally thin — they compute `final_price` via the service and persist via SQLAlchemy.
- **Service layer:** `pricing-api/services.py` contains business logic; currently `calculate_price(cost, margin)` is the single source of truth for pricing calculations.
- **Persistence:** `pricing-api/database.py` configures SQLAlchemy `engine`, `SessionLocal`, and `Base`. Models live in `pricing-api/models.py` and use declarative Base.
- **Schemas:** `pricing-api/schemas.py` defines Pydantic request/response models; response schemas use `orm_mode = True` to accept ORM objects directly.

**Run & Test Commands**
- **Run server (recommended):** `uvicorn app.main:app --reload` — note: the code expects package-style imports (leading dots in `main.py`), so the package should be importable as `app`.
- **Run tests:** `pytest -q` (unit tests currently import `app.services`).

**Important Project-Specific Conventions**
- **Thin routes, fat services:** Keep business logic in `pricing-api/services.py` (or `app/services.py` after renaming), not in route handlers.
- **DB session pattern:** Use the `get_db()` dependency in `pricing-api/routes.py` which yields `SessionLocal()` and ensures `db.close()` in `finally`.
- **Model -> Schema:** Use `ProductResponse` with `orm_mode = True`; route handlers return ORM instances (SQLAlchemy objects) and rely on Pydantic to serialize.
- **Type hints:** Functions use type annotations — preserve them when editing or adding functions.

**Common Pitfalls / Notes for AI agents**
- **Package name mismatch:** Tests import from `app.services`, but the folder in the repo is `pricing-api/`. Python module names cannot contain `-`. Before running or editing code, either:
  - Rename the folder `pricing-api/` to `app/` (preferred), or
  - Update all imports/tests to use a valid package name, and add `__init__.py` if needed.
  Example: move files into `app/` so `app/main.py` uses relative imports as written and `pytest -q` and `uvicorn app.main:app --reload` work.
- **Uvicorn module path:** Prefer `uvicorn app.main:app --reload` (not `pricing-api.main`). If you must run from the file path, add a small runner script, or adjust `PYTHONPATH`.
- **Database file:** SQLite file `pricing.db` is created at project root by `Base.metadata.create_all(bind=engine)` in `main.py`. Tests may write to this file — consider using a temporary DB for integration tests.

**Editing Guidelines for Agents**
- When adding tests or features, follow the existing separation: routes -> services -> models/schemas. Example: new pricing rules belong in `services.py`.
- Keep endpoints idempotent and use `db.commit()` + `db.refresh()` pattern after adding objects (see `create_product` in `routes.py`).
- Use Pydantic schemas for request validation (`ProductCreate`) and response shapes (`ProductResponse`).

**Where to look first when debugging**
- Import issues: check `pricing-api/` vs `app/` mismatch and missing `__init__.py`.
- Runtime DB issues: inspect `pricing-api/database.py` for `DATABASE_URL` and `connect_args`.
- Serialization issues: confirm `orm_mode = True` in `ProductResponse`.

**Quick Examples**
- Compute price: `from pricing-api.services import calculate_price` (in-repo edits should use `from .services import calculate_price` inside package code).
- Create product flow (in `routes.py`): call `services.calculate_price()`, instantiate `models.Product(...)`, `db.add()`, `db.commit()`, `db.refresh()`.

**If you are unsure**
- Run `pytest -q` to see failing imports/tests and inspect stack traces.
- If tests fail with "No module named 'app'": rename `pricing-api/` to `app/` and add `__init__.py` so package imports resolve.

Please review these instructions and tell me which areas you want clarified or expanded (e.g., adding a recommended CONTRIBUTING.md, test fixtures, or a migration to use an in-memory test DB).
