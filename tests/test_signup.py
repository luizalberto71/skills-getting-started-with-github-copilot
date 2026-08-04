def test_deve_inscrever_estudante_quando_email_for_novo(client):
    # Arrange
    activity_name = "Chess Club"
    email = "new_student_signup@mergington.edu"

    # Act
    response = client.post(f"/activities/{activity_name}/signup", params={"email": email})
    activities_response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for {activity_name}"}
    assert email in activities_response.json()[activity_name]["participants"]


def test_deve_retornar_404_quando_atividade_nao_existir_no_signup(client):
    # Arrange
    activity_name = "Unknown Club"
    email = "any_student@mergington.edu"

    # Act
    response = client.post(f"/activities/{activity_name}/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_deve_retornar_400_quando_email_ja_estiver_inscrito(client):
    # Arrange
    activity_name = "Chess Club"
    existing_email = "michael@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": existing_email},
    )

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"


def test_deve_inscrever_em_atividade_com_espaco_no_nome_quando_path_estiver_encoded(client):
    # Arrange
    encoded_activity_name = "Programming%20Class"
    decoded_activity_name = "Programming Class"
    email = "space_name_student@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{encoded_activity_name}/signup",
        params={"email": email},
    )
    activities_response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert email in activities_response.json()[decoded_activity_name]["participants"]
