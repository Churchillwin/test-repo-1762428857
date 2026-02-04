import os
import requests


class ProjectsAPI:
    BASE_URL = "https://testing2000.yougile.com/api-v2"

    def __init__(self):
        token = os.getenv("YOUGILE_TOKEN")
        assert token, "Переменная окружения YOUGILE_TOKEN не задана"

        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }

    def create_project(self, title, users):
        return requests.post(
            f"{self.BASE_URL}/projects",
            headers=self.headers,
            json={
                "title": title,
                "users": users
             }
        )

    def get_project(self, project_id):
        return requests.get(
            f"{self.BASE_URL}/projects/{project_id}",
            headers=self.headers
        )

    def update_project(self, project_id, title):
        return requests.put(
            f"{self.BASE_URL}/projects/{project_id}",
            headers=self.headers,
            json={"title": title}
        )

    def delete_project(self, project_id):
        return requests.delete(
            f"{self.BASE_URL}/projects/{project_id}",
            headers=self.headers
        )
