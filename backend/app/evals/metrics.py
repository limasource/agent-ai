from typing import List, Dict
import time


def calculate_latency(start_time: float, end_time: float) -> float:
    return end_time - start_time


def check_contains(response: str, expected_keywords: List[str]) -> bool:
    response_lower = response.lower()
    return any(keyword.lower() in response_lower for keyword in expected_keywords)


def compute_metrics(results: List[Dict]) -> Dict:
    total = len(results)
    passed = sum(1 for r in results if r["passed"])
    avg_latency = sum(r["latency"] for r in results) / total if total > 0 else 0
    
    return {
        "total_cases": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": passed / total if total > 0 else 0,
        "avg_latency_seconds": avg_latency
    }

