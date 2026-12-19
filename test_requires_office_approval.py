from app.rules import HELPERS


def _f():
    assert 'requires_office_approval' in HELPERS, 'helper requires_office_approval is not registered'
    return HELPERS['requires_office_approval']['fn']


def test_requires_office_approval_example_0():
    assert _f()(**{'order_id': 'office-order-123'}) == True

def test_requires_office_approval_example_1():
    assert _f()(**{'order_id': 'standard-order-456'}) == False


# --- examiner's edge cases ---
def test_office_prefix_standard_true():
    assert _f()(order_id="office-order-123") is True


def test_office_prefix_exact_boundary_true():
    # exactly the prefix with no extra characters after the dash
    assert _f()(order_id="office-") is True


def test_office_prefix_missing_dash_false():
    # missing the required dash after "office"
    assert _f()(order_id="office") is False


def test_office_prefix_wrong_case_false():
    # case‑sensitive check – upper‑case "Office" should not match
    assert _f()(order_id="Office-order-123") is False


def test_office_prefix_no_prefix_false():
    # a normal non‑office order
    assert _f()(order_id="standard-order-456") is False


def test_office_prefix_similar_string_false():
    # similar but does not start with the exact prefix "office-"
    assert _f()(order_id="officeorder-123") is False


def test_office_prefix_leading_space_false():
    # leading whitespace breaks the prefix
    assert _f()(order_id=" office-order-123") is False


def test_empty_string_false():
    # empty order_id should not trigger office approval
    assert _f()(order_id="") is False
