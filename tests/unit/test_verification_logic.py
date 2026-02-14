import pytest
from app.domain.entities import Product, ProductStatus
from app.services.verification_policy import VerificationPolicy

def test_verification_policy_passed():
    product = Product(
        id="1",
        name="Test Product",
        category="Test Category",
        price=10.0,
        currency="USD",
        stock_quantity=5,
        assets=["asset1.jpg"]
    )
    result = VerificationPolicy.evaluate(product)
    assert result.is_passed is True
    assert len(result.reasons) == 0

def test_verification_policy_failed_all_rules():
    product = Product(
        id="1",
        name="",
        category="",
        price=-1.0,
        currency="",
        stock_quantity=-1,
        assets=[]
    )
    result = VerificationPolicy.evaluate(product)
    assert result.is_passed is False
    assert len(result.reasons) == 6
    assert "Name is missing" in result.reasons
    assert "Category is missing" in result.reasons
    assert "Price must be greater than 0" in result.reasons
    assert "Stock quantity cannot be negative" in result.reasons
    assert "At least one asset is required" in result.reasons
    assert "Currency is missing" in result.reasons

def test_verification_policy_missing_asset():
    product = Product(
        id="1",
        name="Test Product",
        category="Test Category",
        price=10.0,
        currency="USD",
        stock_quantity=5,
        assets=[]
    )
    result = VerificationPolicy.evaluate(product)
    assert result.is_passed is False
    assert "At least one asset is required" in result.reasons
