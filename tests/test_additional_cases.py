"""Casos adicionales de límites y validaciones solicitados por la rúbrica."""

from dataclasses import FrozenInstanceError

import pytest

from frc_incidents.domain import DomainValidationError, Incident, Prediction
from frc_incidents.repositories import IncidentCsvRepository, TrainingCsvRepository
from frc_incidents.service import IncidentClassificationService, PriorityPolicy


@pytest.mark.parametrize("amount,urgent,expected", [
    (999.99, False, "LOW"),
    (1000, False, "MEDIUM"),
    (9999.99, False, "MEDIUM"),
    (10000, False, "HIGH"),
    (20, True, "HIGH"),
])
def test_priority_boundaries(amount, urgent, expected):
    incident = Incident("FRC-LIMIT", "Descripción de prueba", amount, urgent)
    assert PriorityPolicy().calculate(incident) == expected


@pytest.mark.parametrize("identifier,description,amount", [
    ("  ", "Descripción de prueba", 20),
    ("FRC-1", "corta", 20),
    ("FRC-1", "Descripción de prueba", -1),
])
def test_invalid_incident_is_rejected(identifier, description, amount):
    with pytest.raises(DomainValidationError):
        Incident(identifier, description, amount, False)


def test_dataclasses_are_immutable():
    incident = Incident("FRC-1", "Descripción de prueba", 20, False)
    prediction = Prediction("FRC-1", "transfer_risk", 0.8, "LOW", "Revisión humana")
    with pytest.raises(FrozenInstanceError):
        incident.amount_eur = 100
    with pytest.raises(FrozenInstanceError):
        prediction.priority = "HIGH"


def test_csv_false_and_training_pairs():
    incidents = IncidentCsvRepository().load("data/incidents.csv")
    training = TrainingCsvRepository().load("data/training.csv")
    assert len(incidents) == 3
    assert any(incident.urgent is False for incident in incidents)
    assert training and all(len(pair) == 2 for pair in training)


def test_service_preserves_order_and_count(classifier):
    incidents = [
        Incident("FRC-A", "Transferencia sospechosa", 100, False),
        Incident("FRC-B", "Documento de cliente caducado", 11000, False),
    ]
    predictions = IncidentClassificationService(classifier, PriorityPolicy()).classify_all(incidents)
    assert [item.incident_id for item in predictions] == ["FRC-A", "FRC-B"]
    assert len(predictions) == len(incidents)
    assert all("Requiere revisión humana" in item.explanation for item in predictions)
