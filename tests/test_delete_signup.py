def test_deve_remover_estudante_quando_estiver_inscrito(client):
    # Arrange
    activity_name = "Chess Club"
    email = "daniel@mergington.edu"

    # Act
    response = client.delete(f"/activities/{activity_name}/signup", params={"email": email})
    activities_response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Removed {email} from {activity_name}"}
    assert email not in activities_response.json()[activity_name]["participants"]


def test_deve_retornar_404_quando_atividade_nao_existir_no_delete_signup(client):
    # Arrange
    activity_name = "Unknown Club"
    email = "any_student@mergington.edu"

    # Act
    response = client.delete(f"/activities/{activity_name}/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_deve_retornar_404_quando_email_nao_estiver_inscrito_no_delete_signup(client):
    # Arrange
    activity_name = "Chess Club"
    email = "not_enrolled_student@mergington.edu"

    # Act
    response = client.delete(f"/activities/{activity_name}/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Student not signed up for this activity"


def test_deve_manter_consistencia_quando_fluxo_for_signup_e_delete(client):
    # Arrange
    activity_name = "Gym Class"
    email = "signup_then_delete@mergington.edu"

    # Act
    signup_response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )
    delete_response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )
    activities_response = client.get("/activities")

    # Assert
    assert signup_response.status_code == 200
    assert delete_response.status_code == 200
    assert email not in activities_response.json()[activity_name]["participants"]
