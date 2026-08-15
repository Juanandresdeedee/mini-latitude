import json

from agent import run_agent


def replay_trace(trace_file):
    with open(trace_file) as file:
        trace = json.load(file)

    input_data = trace["input"]

    result = run_agent(
        input_data["a"],
        input_data["b"],
        input_data["operation"],
    )

    return result