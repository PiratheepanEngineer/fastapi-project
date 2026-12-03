# fastapi-project

Sweet Crumbs API built with FastAPI.

## Build and run with Docker

From the project root, build the image and start the API:

```powershell
docker build -t sweet-crumbs-api .
docker run --rm -p 8000:8000 sweet-crumbs-api
```

Open the interactive API documentation at <http://localhost:8000/docs>.

## Run tests

Install the development dependencies and run the test suite:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest
```
