import pytest

from src.manager import Manager
from src.models import Parameters

def test_tenant_total_due_pln():
    manager = Manager(Parameters())
    apartment_settlement = manager.get_settlement("apart-polanka",2025,1)
    if apartment_settlement is not None:
        tenant_settlements = manager.create_tenants_settlements(apartment_settlement)
        if tenant_settlements is not None:
            sum = 0
            for tenant_set in tenant_settlements:
                sum+= tenant_set.total_due_pln
            assert sum == apartment_settlement.total_due_pln 

def test_get_tax():
    manager = Manager(Parameters())
    assert manager.get_tax(2025,1,0.085) == 638.0