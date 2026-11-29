from maintenance_records import MaintenanceRecords
import pytest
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