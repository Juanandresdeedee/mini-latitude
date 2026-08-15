from tools import calculator
from tracer import save_trace
from evaluator import evaluate_trace
from analyzer import analyze_trace


def run_agent(a, b, operation):
    try:
        result = calculator(a, b, operation)

        data = {
            "input": {
                "a": a,
                "b": b,
                "operation": operation,
            },
            "tool": "calculator",
            "output": result,
            "status": "success",
        }

    except Exception as error:
        data = {
            "input": {
                "a": a,
                "b": b,
                "operation": operation,
            },
            "tool": "calculator",
            "output": None,
            "status": "error",
            "error_type": type(error).__name__,
            "error_message": str(error),
        }

    evaluation = evaluate_trace(data)
    data["evaluation"] = evaluation
    
    analysis = analyze_trace(data)
    data["analysis"] = analysis


    trace_file = save_trace(data)
    data["trace_file"] = str(trace_file)

    return data