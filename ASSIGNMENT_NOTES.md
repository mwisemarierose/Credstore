# Product Verification Task - Assignment Notes

## Architecture Choices
- **Layered Architecture**: Strictly follows `API -> Use Case -> Application Service -> Domain -> Repositories/Adapters`.
- **Dependency Injection**: Decouples business logic from infrastructure using FastAPI's dependency injection.
- **Unit of Work**: Manages transaction boundaries across multiple repositories (MySQL/SQLite and MongoDB/Mock).
- **Domain-Driven Design (DDD)**: Uses rich entities (`Product`) and Domain Events to manage state and side effects.

## Storage Strategy
- **Relational (MySQL/SQLite)**: Stores core product records (`id`, `name`, `status`, `price`, etc.).
- **Document (MongoDB/Mock)**: Stores detailed verification results and checklist documents.

---

## Local Running Options

### Option 1: Zero-Dependency Mode (Default)
This mode requires **no external databases**. It uses SQLite (In-memory) and an In-memory mock for MongoDB.

1. **Setup**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. **Run API**:
   ```bash
   uvicorn app.main:app --reload
   ```
3. **Run Tests**:
   ```bash
   python3 -m pytest
   ```

### Option 2: External Database Mode
If you have MySQL and MongoDB installed locally (or via Docker), you can use them:

1. **Configure**: Open `app/infrastructure/config.py` and set:
   - `USE_MOCK_STORAGE = False`
   - Update `MYSQL_URL` and `MONGODB_URL` if necessary.
2. **Run API**:
   ```bash
   uvicorn app.main:app --reload
   ```

---

## Verification & Testing
- **Swagger UI**: Accessible at [http://localhost:8000/docs](http://localhost:8000/docs) once the server is running.
- **Automated Tests**:
  - `tests/unit/`: Logic tests for the verification policy.
  - `tests/integration/`: End-to-end flow tests from product creation to verification.
