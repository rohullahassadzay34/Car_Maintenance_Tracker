from maintenance_records import MaintenanceRecords
import pytest
from datetime import datetime
def test_add_record():
    test = MaintenanceRecords()
    test.add_record('Oil change', '2026-11-20', 120000, 50)
    record = test.get_records()
    assert len(record) == 1
    assert record[0]['maintenance_type'] == 'Oil change'
    assert record[0]['date'] == '2026-11-20'
    assert record[0]['mileage'] == 120000
    assert record[0]['cost'] == 50


def test_add_negative_mileage():
    test_2 = MaintenanceRecords()
    with pytest.raises(ValueError):
        test_2.add_record('Oil Change', '2026-12-12', -10, 10)


def test_add_invalid_date():
    test_3 = MaintenanceRecords()
    with pytest.raises(ValueError):
        test_3.add_record('tire change', '2022/12/12', 122, 34)

def test_add_negative_cost():
    test_4 = MaintenanceRecords()
    with pytest.raises(ValueError):
        test_4.add_record('tire change', '2022-12-12', 122, -34)

def test_cost_calculation():
    test_5 = MaintenanceRecords()
    test_5.add_record('Oil change', '2026-11-20', 120000, 50)
    test_5.add_record('Tire change', '2026-11-21', 120100, 100)
    total_cost = test_5.calculate_cost()
    assert total_cost == 150

def test_search_records():
    test_6 = MaintenanceRecords()
    test_6.add_record('Oil change', '2026-11-20', 120000, 50)
    test_6.add_record('Tire change', '2026-11-21', 120100, 100)
    matched_records = test_6.search_records('Oil change', '2026-11-20')
    assert len(matched_records) == 1
    assert matched_records[0]['maintenance_type'] == 'Oil change'
    assert matched_records[0]['date'] == '2026-11-20'
    assert matched_records[0]['mileage'] == 120000
    assert matched_records[0]['cost'] == 50


def test_is_oil_change_due():
    test_7 = MaintenanceRecords()
    today = datetime.now().strftime("%Y-%m-%d")
    test_7.add_record('Oil change', today, 120000, 50)
    test_7.add_record('Tire change', '2026-11-20', 120100, 100)
    assert test_7.is_oil_change_due(125000) == True
    assert test_7.is_oil_change_due(122000) == False
