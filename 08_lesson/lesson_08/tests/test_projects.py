import os
import pytest
from lesson_08.api.projects_api import ProjectsAPI


@pytest.fixture
def api():
    return ProjectsAPI()


@pytest.fixture
def valid_user():
    user_id = os.getenv("YOUGILE_USER_ID")
    assert user_id, "YOUGILE_USER_ID не задан"
    return {user_id: "admin"}

def test_create_project_positive(api, valid_user):
    response = api.create_project("Test Project", valid_user)
    assert response.status_code in (200, 201)
    project_id = response.json()["id"]

    api.delete_project(project_id)


def test_get_project_positive(api, valid_user):
    created = api.create_project("Project for GET", valid_user)
    project_id = created.json()["id"]

    response = api.get_project(project_id)
    assert response.status_code in (200, 201)
    assert response.json()["id"] == project_id

    api.delete_project(project_id)


def test_update_project_positive(api, valid_user):
    created = api.create_project("Old Title", valid_user)
    project_id = created.json()["id"]

    response = api.update_project(project_id, "New Title")
    assert response.status_code in (200, 201)

    # 🔹 проверяем результат через GET
    get_response = api.get_project(project_id)
    assert get_response.status_code == 200
    assert get_response.json()["title"] == "New Title"

    api.delete_project(project_id)

def test_create_project_negative_no_title(api, valid_user):
    response = api.create_project("", valid_user)
    assert response.status_code == 400


def test_get_project_negative_invalid_id(api):
    response = api.get_project("00000000-0000-0000-0000-000000000000")
    assert response.status_code in (400, 404)


def test_update_project_negative_invalid_id(api):
    response = api.update_project("00000000-0000-0000-0000-000000000000", "New Title")
    assert response.status_code in (400, 404)
