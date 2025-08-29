"""
JESCO Analytics Data API

Simple REST API for retrieving banking account analytics data.
Serves data from JSON files in the data/ folder structure.
"""

import json
from pathlib import Path
from typing import Dict, Any

from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()


app = FastAPI(
    title="JESCO Analytics Data API",
    description="REST API for retrieving banking account analytics data",
    version="1.0.0"
)

cors_origins = os.getenv("CORS_ALLOWED_ORIGINS", "*")
allowed_origins = cors_origins.split(",") if cors_origins != "*" else ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

DATA_DIR = Path(__file__).parent / "data"
VALID_PORTALS = ["jesco", "saracoti"]


def verify_api_key(x_api_key: str = Header(...)):
    """Simple API key verification via header"""
    expected_key = os.getenv("JESCO_API_SERVICE_KEY")
    if not expected_key:
        raise HTTPException(status_code=500, detail="API key not configured")
    if not x_api_key or x_api_key != expected_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return x_api_key


def load_json_file(portal: str, account_id: str, data_type: str) -> Dict[str, Any]:
    """Load JSON data file for given portal/account/type"""
    file_path = DATA_DIR / portal / account_id / f"{data_type}.json"
    
    if not file_path.exists():
        raise HTTPException(
            status_code=404, 
            detail=f"Data file not found: {data_type} for account {account_id} in portal {portal}"
        )
    
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error reading data file: {str(e)}"
        )


def validate_portal(portal: str) -> str:
    """Validate portal parameter"""
    if portal not in VALID_PORTALS:
        raise HTTPException(
            status_code=404, 
            detail=f"Portal '{portal}' not found. Available portals: {VALID_PORTALS}"
        )
    return portal


def validate_account(portal: str, account_id: str) -> str:
    """Validate account exists for portal"""
    account_path = DATA_DIR / portal / account_id
    if not account_path.exists() or not account_path.is_dir():
        raise HTTPException(
            status_code=404, 
            detail=f"Account '{account_id}' not found in portal '{portal}'"
        )
    return account_id


@app.get("/api/portals")
async def list_portals(_: str = Depends(verify_api_key)):
    """List available portals"""
    return {"portals": VALID_PORTALS}


@app.get("/api/accounts/{portal}")
async def list_accounts(
    portal: str, 
    _: str = Depends(verify_api_key)
):
    """List accounts for a portal"""
    portal = validate_portal(portal)
    portal_path = DATA_DIR / portal
    
    if not portal_path.exists():
        raise HTTPException(status_code=404, detail=f"Portal '{portal}' not found")
    
    accounts = []
    for item in portal_path.iterdir():
        if item.is_dir() and not item.name.startswith('.'):
            accounts.append(item.name)
    
    return {
        "portal": portal,
        "accounts": sorted(accounts)
    }


@app.get("/api/accounts/{portal}/{account_id}/portfolio")
async def get_portfolio(
    portal: str, 
    account_id: str,
    _: str = Depends(verify_api_key)
):
    """Get portfolio summary data"""
    portal = validate_portal(portal)
    account_id = validate_account(portal, account_id)
    return load_json_file(portal, account_id, "portfolio")


@app.get("/api/accounts/{portal}/{account_id}/positions")
async def get_positions(
    portal: str, 
    account_id: str,
    _: str = Depends(verify_api_key)
):
    """Get account positions"""
    portal = validate_portal(portal)
    account_id = validate_account(portal, account_id)
    return load_json_file(portal, account_id, "positions")


@app.get("/api/accounts/{portal}/{account_id}/activity")
async def get_activity(
    portal: str, 
    account_id: str,
    _: str = Depends(verify_api_key)
):
    """Get account activity"""
    portal = validate_portal(portal)
    account_id = validate_account(portal, account_id)
    return load_json_file(portal, account_id, "activity")


@app.get("/api/accounts/{portal}/{account_id}/performance")
async def get_performance(
    portal: str, 
    account_id: str,
    _: str = Depends(verify_api_key)
):
    """Get performance data"""
    portal = validate_portal(portal)
    account_id = validate_account(portal, account_id)
    return load_json_file(portal, account_id, "performance")


@app.get("/api/accounts/{portal}/{account_id}/trades")
async def get_trades(
    portal: str, 
    account_id: str,
    _: str = Depends(verify_api_key)
):
    """Get trading data"""
    portal = validate_portal(portal)
    account_id = validate_account(portal, account_id)
    return load_json_file(portal, account_id, "trades")


@app.get("/api/accounts/{portal}/{account_id}/fixed-income")
async def get_fixed_income(
    portal: str, 
    account_id: str,
    _: str = Depends(verify_api_key)
):
    """Get fixed income data"""
    portal = validate_portal(portal)
    account_id = validate_account(portal, account_id)
    return load_json_file(portal, account_id, "fixed-income")


@app.get("/api/accounts/{portal}/{account_id}/commissions")
async def get_commissions(
    portal: str, 
    account_id: str,
    _: str = Depends(verify_api_key)
):
    """Get commission data (Saracoti only)"""
    portal = validate_portal(portal)
    
    if portal != "saracoti":
        raise HTTPException(
            status_code=404, 
            detail="Commissions endpoint only available for Saracoti portal"
        )
    
    account_id = validate_account(portal, account_id)
    return load_json_file(portal, account_id, "commissions")


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "jesco-analytics-api"}


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 3001))
    uvicorn.run(app, host="0.0.0.0", port=port)