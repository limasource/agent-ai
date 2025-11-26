import asyncio
import json
import time
from pathlib import Path
from app.agents.base_agent import agent
from app.evals.metrics import calculate_latency, check_contains, compute_metrics


async def run_evaluation():
    eval_file = Path(__file__).parent / "datasets" / "small_eval_set.jsonl"
    
    results = []
    
    with open(eval_file, "r") as f:
        for line in f:
            test_case = json.loads(line)
            input_text = test_case["input"]
            expected = test_case["expected_contains"]
            
            start = time.time()
            response = await agent.generate_response([], input_text)
            end = time.time()
            
            latency = calculate_latency(start, end)
            passed = check_contains(response, expected)
            
            results.append({
                "input": input_text,
                "response": response,
                "expected": expected,
                "passed": passed,
                "latency": latency
            })
            
            print(f"Input: {input_text}")
            print(f"Response: {response}")
            print(f"Passed: {passed} | Latency: {latency:.2f}s\n")
    
    metrics = compute_metrics(results)
    
    print("=" * 50)
    print("EVALUATION SUMMARY")
    print("=" * 50)
    print(f"Total cases: {metrics['total_cases']}")
    print(f"Passed: {metrics['passed']}")
    print(f"Failed: {metrics['failed']}")
    print(f"Pass rate: {metrics['pass_rate']:.2%}")
    print(f"Avg latency: {metrics['avg_latency_seconds']:.2f}s")


if __name__ == "__main__":
    asyncio.run(run_evaluation())

