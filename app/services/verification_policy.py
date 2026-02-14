from ..domain.entities import Product, VerificationResult
from typing import List

class VerificationPolicy:
    @staticmethod
    def evaluate(product: Product) -> VerificationResult:
        checks = {
            "name_present": bool(product.name),
            "category_present": bool(product.category),
            "currency_present": bool(product.currency),
            "price_positive": product.price > 0,
            "stock_non_negative": product.stock_quantity >= 0,
            "has_assets": len(product.assets) >= 1
        }
        
        reasons = []
        if not checks["name_present"]: reasons.append("Name is missing")
        if not checks["category_present"]: reasons.append("Category is missing")
        if not checks["currency_present"]: reasons.append("Currency is missing")
        if not checks["price_positive"]: reasons.append("Price must be greater than 0")
        if not checks["stock_non_negative"]: reasons.append("Stock quantity cannot be negative")
        if not checks["has_assets"]: reasons.append("At least one asset is required")

        is_passed = all(checks.values())
        
        return VerificationResult(
            product_id=product.id,
            checks=checks,
            reasons=reasons,
            is_passed=is_passed
        )
