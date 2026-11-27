
def test_api_get(playwright):    #this is pytest playwright test function
    # Create a new browser context

    #request = playwright.request.new_context()

    request = playwright.request.new_context(
        extra_http_headers={
            "Authorization": "Bearer YOUR_API_TOKEN",
            "X-Api_key":"free_user_3KVsA0MPm5mbcM5Kh49oQGwXHwo"
            }
        )

    #response = request.get("https://jsonplaceholder.typicode.com/posts/1")
    response = request.get("https://reqres.in/api/users?page=1")

    assert response.status == 200
    json_data = response.json()
    print(json_data)

    assert json_data["id"] == 1
    request.dispose()
    print("API test completed successfully.")


