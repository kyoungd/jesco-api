# JESCO Analytics API

Simple REST API for retrieving banking account analytics data from JSON files.

## Quick Start

```bash
# Run the application
./run.sh
```

The API will be available at `http://localhost:3001`

## API Documentation

Once running, visit `http://localhost:3001/docs` for interactive API documentation.

## Authentication

All endpoints require an `X-API-Key` header with the service key from `.env`:
```
X-API-Key: dev-1234567890abcdef
```

The API key is configured via the `JESCO_API_SERVICE_KEY` environment variable in `.env`.

## Available Endpoints

### Utility Endpoints
- `GET /api/portals` - List available portals
- `GET /api/accounts/{portal}` - List accounts for a portal
- `GET /health` - Health check

### Account Data Endpoints
- `GET /api/accounts/{portal}/{accountId}/portfolio` - Portfolio summary
- `GET /api/accounts/{portal}/{accountId}/positions` - Account positions
- `GET /api/accounts/{portal}/{accountId}/activity` - Account activity
- `GET /api/accounts/{portal}/{accountId}/performance` - Performance data
- `GET /api/accounts/{portal}/{accountId}/trades` - Trading data
- `GET /api/accounts/{portal}/{accountId}/fixed-income` - Fixed income data
- `GET /api/accounts/{portal}/{accountId}/commissions` - Commission data (Saracoti only)

## Example Usage

```bash
# List all portals
curl -H "X-API-Key: dev-1234567890abcdef" http://localhost:3001/api/portals

# Get portfolio data
curl -H "X-API-Key: dev-1234567890abcdef" http://localhost:3001/api/accounts/jesco/JESCO001/portfolio
```

## Project Structure

```
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── run.sh              # Startup script
├── data/               # JSON data files
│   ├── jesco/
│   │   └── JESCO001/
│   └── saracoti/
│       └── JESCO001/
└── docs/
    └── api-schema.yaml # OpenAPI specification
```