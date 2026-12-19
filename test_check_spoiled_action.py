from app.rules import HELPERS


def _f():
    assert 'check_spoiled_action' in HELPERS, 'helper check_spoiled_action is not registered'
    return HELPERS['check_spoiled_action']['fn']


def test_check_spoiled_action_example_0():
    assert _f()(**{'has_photo': True}) == 'issue_credit'

def test_check_spoiled_action_example_1():
    assert _f()(**{'has_photo': False}) == 'ask_for_photo'


# --- examiner's edge cases ---
def test_spoiled_action_true():
    assert _f(has_photo=True) == "issue_credit"


def test_spoiled_action_false():
    assert _f(has_photo=False) == "ask_for_photo"


def test_spoiled_action_int_one():
    # int 1 is truthy and should be treated like True
    assert _f(has_photo=1) == "issue_credit"


def test_spoiled_action_int_zero():
    # int 0 is falsy and should be treated like False
    assert _f(has_photo=0) == "ask_for_photo"


def test_spoiled_action_bool_expression_true():
    # Boolean expression that evaluates to True
    assert _f(has_photo=(5 > 2)) == "issue_credit"


def test_spoiled_action_bool_expression_false():
    # Boolean expression that evaluates to False
    assert _f(has_photo=(5 < 2)) == "ask_for_photo"


def test_spoiled_action_none_raises_type_error():
    # Passing None is not a valid bool; expect a TypeError (or similar)
    try:
        _f(has_photo=None)
    except Exception as exc:
        assert isinstance(exc, TypeError)
    else:
        assert False, "Expected a TypeError when has_photo is None"
