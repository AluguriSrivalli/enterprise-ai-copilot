# pytest — Automated Testing

## What pytest does
pytest discovers and runs Python tests. Test files commonly start with `test_`; test functions commonly start with `test_`.

## Commands
```powershell
python -m pytest
python -m pytest -v
python -m pytest -q
python -m pytest tests\test_api.py -v
python -m pytest -k "ticket"
python -m pytest -x
python -m pytest --tb=short
```
`-v` verbose; `-q` quiet; `-k` selects by test name; `-x` stops after first failure; `--tb=short` shortens tracebacks.

## Assertions
```python
def test_priority_classifier():
    result = classify_priority("The service is down")
    assert result == "High"
```
An assertion checks the expected outcome. A failure gives pytest a useful mismatch report.

## Fixtures
Fixtures provide reusable test setup or data:
```python
import pytest

@pytest.fixture
def sample_ticket():
    return {"customer_name": "Ravi", "priority": "High"}

def test_priority(sample_ticket):
    assert sample_ticket["priority"] == "High"
```
A fixture using `yield` can perform cleanup after the test:
```python
@pytest.fixture
def resource():
    item = create_resource()
    yield item
    delete_resource(item)
```

## Parametrization
```python
@pytest.mark.parametrize(
    "description, expected",
    [
        ("Payment failed", "Billing"),
        ("Cannot sign in", "Account Access"),
        ("App crashes", "Technical Issue"),
    ],
)
def test_category(description, expected):
    assert classify_ticket(description) == expected
```
One test function runs against multiple input/output cases.

## FastAPI TestClient
```python
def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
```
TestClient exercises the application in-process; it does not require Uvicorn to be running separately.

## Database integration tests
The project uses a separate `copilot_test_db`. Before running tests, verify the database URL and ensure test setup/teardown cannot target the development database. Fixtures may create or drop tables; understand their scope before running them.

## Troubleshooting
- **pytest not found:** activate `.venv`; run `python -m pip install pytest`.
- **Connection refused:** check Docker Desktop, database health, published host port, and test URL.
- **Passes alone, fails in suite:** investigate shared state, test order dependencies, incomplete cleanup, and fixture scope.
- **Unexpected DB changes:** stop and inspect the test database URL and fixture teardown before rerunning.

## Good habits
Test success, failure, and boundary cases. Keep tests independent. Use unit tests for isolated logic and integration tests for components working together. Never point destructive test fixtures at production data.
