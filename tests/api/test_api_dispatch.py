# import requests


# def test_fleetbase_api_health():
#     # Pointing it to the running local fleetbase core API engine
#     url = "http://localhost:8000/api"  # pointing it to our local host/ url

#     try:
#         # getting the data from server and wait time is 5 seconds
#         response = requests.get(url, timeout=5)
#         # Even if we get welcome message/404, we get to know the server is up
#         assert response.status_code < 500, \
#             f"Server Error: {response.status_code}"
#     except requests.exceptions.ConnectionError:
#         assert (
#             False), "Could not connect to the Fleetbase API. Ensure docker compose is running"
