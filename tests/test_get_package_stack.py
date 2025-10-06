# import pytest
from scripts.get_package_stack import get_package_stack

def test_get_package_stack_returns_standard_package():
  assert get_package_stack(10, 10, 10, 10) == "Standard"

def test_get_package_stack_returns_special_package():
  assert get_package_stack(151, 10, 10, 10) == "Special"

def test_get_package_stack_returns_rejected_package():
  assert get_package_stack(151, 10, 10, 100) == "Rejected"
