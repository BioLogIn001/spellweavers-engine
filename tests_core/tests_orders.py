"""Order parsing: a malformed number in an order counts as a missing one and never raises."""
import pytest

from spellweavers.default.class_default_orders import DefaultOrders

ORDER = {'matchID': 1, 'turnNum': 1, 'participantID': 1}


@pytest.mark.parametrize(('number', 'valid'), [
    ('21', True),
    ('²', False),  # superscript two: str.isdigit() is true, int() raises
    ('9' * 5000, False),  # int() refuses strings this long
], ids=['plain', 'superscript', 'too_long'])
def test_order_number_strings(number, valid):
    orders = DefaultOrders()
    assert (orders.validate_json_order(ORDER | {'matchID': number}, 21, 1, [1]) == []) == valid

    order = orders.parse_json_order(
        ORDER | {'orderTargetLH': number, 'paralyzeOrders': {number: 1}, 'charmOrders': {number: 'F'}, 'attackOrders': {number: 2}},
        10, ['F', '-'], [1])
    assert order.order_target_lh == (21 if valid else -1)
    assert order.paralyze_orders == ({2: 21} if valid else {})
    assert order.charm_orders == ({2: (21, 'F')} if valid else {})
    assert order.attack_orders == ({21: 2} if valid else {})
