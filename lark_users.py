import requests

def get_all_users(token):
    #Get all users without considering department
    url = "https://open.larksuite.com/open-apis/contact/v3/users?department_id=0"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    users = []

    while True:
        response = requests.get(url, headers=headers).json()

        users.extend(response["data"]["items"])

        if not response["data"]["has_more"]:
            break

        page_token = response["data"]["page_token"]
        url = f"https://open.larksuite.com/open-apis/contact/v3/users?page_size=50&page_token={page_token}"

    return users
