"""Exercise 01: Build a token usage report.

Scenario
--------
You are tracking calls to language models in a small AI application. Each call
records its model name and the number of input and output tokens. Write a
function that summarizes the usage and estimates its cost.

Your task
---------
Implement ``build_usage_report`` below. It receives:

* ``requests``: a list of dictionaries. Each dictionary has ``model``,
  ``input_tokens``, and ``output_tokens`` keys.
* ``pricing``: a dictionary mapping each model name to its input and output
  price per 1,000,000 tokens.

Return a dictionary with this structure:

{
    "total_requests": 2,
    "total_input_tokens": 1500,
    "total_output_tokens": 400,
    "total_cost_usd": 0.00095,
    "by_model": {
        "model-a": {
            "requests": 2,
            "input_tokens": 1500,
            "output_tokens": 400,
            "cost_usd": 0.00095,
        }
    },
}

Requirements
------------
1. Count requests and add up input and output tokens.
2. Calculate each call's cost using the model's prices:
   input_tokens * input_price_per_million / 1_000_000, plus
   output_tokens * output_price_per_million / 1_000_000.
3. Aggregate the counts and costs overall and separately for each model.
4. An empty request list should return zero totals and an empty ``by_model``.
5. You can assume every request has valid nonnegative integer token counts and
   that every model in ``requests`` exists in ``pricing``.

Run your work with:

    uv run python exercises/01_token_usage_report.py

Tip: first solve it with a loop and dictionaries. You can add helper functions
if you want, but keep the return shape exactly as shown.
"""



# {
#     "total_requests": 2,
#     "total_input_tokens": 1500,
#     "total_output_tokens": 400,
#     "total_cost_usd": 0.00095,
#     "by_model": {
#         "model-a": {
#             "requests": 2,
#             "input_tokens": 1500,
#             "output_tokens": 400,
#             "cost_usd": 0.00095,
#         }
#     },
# }


def build_usage_report(requests: list[dict], pricing: dict) -> dict:
    """Return overall and per-model token counts and estimated costs."""
    # TODO: implement the requirements above.
    total_requests = len(requests)
    total_input_tokens  = 0
    total_output_tokens = 0
    for request in requests:
        total_input_tokens+=request["input_tokens"]
        total_output_tokens+=request["output_tokens"]

    models = {}
    for request in requests:
        model = request["model"]
        if model not in models:
            models[model] = {
                "requests": 1,
                "input_tokens": request["input_tokens"],
                "output_tokens": request["output_tokens"],
                "cost_usd": 0
                }
        else: 
            models[model]["requests"]+=1
            models[model]["input_tokens"]+=request["input_tokens"]
            models[model]["output_tokens"]+=request["output_tokens"]


    total_cost_usd = 0
    for model in models:
        # (input_tokens * input_price_per_million / 1_000_000) +
        # ( output_tokens * output_price_per_million) / 1_000_000
        models[model]["cost_usd"] = (
            models[model]["input_tokens"]
            * pricing[model]["input_per_million"] / 1_000_000
            + models[model]["output_tokens"]
            * pricing[model]["output_per_million"] / 1_000_000
        )
        total_cost_usd += models[model]["cost_usd"]


    return {
        "total_requests": total_requests,
        "total_input_tokens": total_input_tokens,
        "total_output_tokens": total_output_tokens,
        "total_cost_usd": total_cost_usd,
        "by_model" :  models
    }



if __name__ == "__main__":
    sample_requests = [
        {"model": "model-a", "input_tokens": 1000, "output_tokens": 200},
        {"model": "model-b", "input_tokens": 500, "output_tokens": 100},
        {"model": "model-a", "input_tokens": 500, "output_tokens": 200},
    ]

    sample_pricing = {
        "model-a": {"input_per_million": 0.50, "output_per_million": 1.50},
        "model-b": {"input_per_million": 1.00, "output_per_million": 2.00},
    }

    report = build_usage_report(sample_requests, sample_pricing)
    print(report)
