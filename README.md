# Cloud Cafe Chatbot (CodeAlpha Task 4)

A retrieval-based chatbot. It scores the user's message against known question patterns
(ignoring common stop words) and replies with the best answer, or a fallback.

## Run the tests
    python -m unittest -v

## Deploy on AWS
1. Lambda: create a Python function, paste `lambda_function.py`, click Deploy.
2. API Gateway: HTTP API with route `POST /chat` pointing to the function.
3. In the API's CORS settings, allow origin `*`, method `POST`, header `content-type`.
4. Set throttling (rate 5, burst 10).

## Try it
    curl -X POST YOUR_API_URL/chat -H "Content-Type: application/json" -d '{"message":"hi"}'

## Limitations
- Matches words only, so it cannot understand meaning or misspellings.
- The API has no login; delete it after your demo.
