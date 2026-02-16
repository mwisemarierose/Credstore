# Product Verification Task

## Architecture Choices
- **Layered Architecture**: Strictly follows `API -> Use Case -> Application Service -> Domain -> Repositories/Adapters`.
- **Dependency Injection**: Used to decouple business logic from infrastructure. FastAPI's `Depends` is used to inject the Unit of Work and Event Dispatcher.
- **Unit of Work Pattern**: Implemented to manage transaction boundaries and ensure atomicity across diverse storage engines (Relational and Document).
- **Domain-Driven Design (DDD)**:
    - **Entities**: The `Product` entity contains the state and valid transition logic (`activate`, `reject`).
    - **Domain Events**: Dispatched upon creation and verification completion to allow for horizontal scaling or side-effect management without coupling.

## Storage Strategy
- **Relational (MySQL / SQLite)**:
    - **What**: Core product record (`id`, `name`, `category`, `price`, `currency`, `stock_quantity`, `status`).
    - **Why**: These are highly structured attributes that require strong consistency and are the primary targets for complex queries and relational integrity.
- **Document (MongoDB / In-Memory Mock)**:
    - **What**: Verification ফলাফল (results), checklist details, validation reasons, and failure metadata.
    - **Why**: Verification checks can evolve rapidly. Using a document-based store allows for storing flexible "audit trails" of checks without requiring schema migrations for every new verification rule.

## Assumptions and Tradeoffs
- **Asynchronous Stack**: Used `aiomysql`, `motor`, and `aiosqlite` to align with FastAPI's asynchronous nature for high performance.
- **Event Dispatcher**: Implemented as a dummy in-memory dispatcher. The tradeoff is that events are lost if the process crashes, but it meets the requirement for a test-friendly local implementation without external infra.
- **Verification Trigger**: Assumed that verification is a manual/external trigger (`POST /verify`) rather than automatic on creation, to allow for complex manual review workflows.
- **Data Persistence**: Defaulted to "Mock/In-Memory" mode for the interview reviewer to allow immediate execution without Docker/DB setup.
- **Price Constraints**: Relaxed API-level validation (allowing negative prices) as per user request to demonstrate the **Verification Layer** and domain policy acting as the primary business logic gatekeeper.

---

## Local Running Options

### Option 1: Zero-Dependency Mode (Default)
Requires **no external databases**. Uses SQLite (In-memory) and In-memory mock for MongoDB.

1. **Setup**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. **Run API**:
   ```bash
   uvicorn app.main:app --reload
   # OR
   python3 -m app.main
   ```
3. **Run Tests**:
   ```bash
   python3 -m pytest
   ```

### Option 2: External Database Mode
Connects to real MySQL and MongoDB.

1. **Configure**: In `app/infrastructure/config.py`:
   - Set `USE_MOCK_STORAGE = False`
   - Update `MYSQL_URL` and `MONGODB_URL`.
2. **Run API**:
   ```bash
   uvicorn app.main:app --reload
   ```

---

## Verification & Testing
- **Swagger Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Unit Tests**: `tests/unit/test_verification_logic.py` (Validates the policy).
- **Integration Tests**: `tests/integration/test_product_flow.py` (Validates the end-to-end multi-db flow).
