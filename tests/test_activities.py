def test_deve_retornar_todas_atividades_quando_listar_activities(client):
    # Arrange
    required_fields = {"description", "schedule", "max_participants", "participants"}

    # Act
    response = client.get("/activities")
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert isinstance(payload, dict)
    assert payload

    first_activity = next(iter(payload.values()))
    assert required_fields.issubset(first_activity.keys())
    assert isinstance(first_activity["participants"], list)
