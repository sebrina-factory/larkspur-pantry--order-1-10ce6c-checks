from app.rules import HELPERS


def _f():
    assert 'check_allergen_swap' in HELPERS, 'helper check_allergen_swap is not registered'
    return HELPERS['check_allergen_swap']['fn']


def test_check_allergen_swap_example_0():
    assert _f()(**{'contains_declared_allergen': True}) == True

def test_check_allergen_swap_example_1():
    assert _f()(**{'contains_declared_allergen': False}) == False


# --- examiner's edge cases ---
def test_allergen_declared_true():
    # Boundary: declared allergen present (True)
    assert _f()(contains_declared_allergen=True) is True


def test_allergen_declared_false():
    # Boundary: no declared allergen (False, also the “zero” case)
    assert _f()(contains_declared_allergen=False) is False


def test_allergen_invalid_type_raises():
    # Anything outside the bool domain should raise a TypeError (exception rule)
    try:
        _f()(contains_declared_allergen=None)
    except Exception as exc:
        assert isinstance(exc, TypeError)
    else:
        # If no exception is raised, the function is incorrectly accepting invalid input
        assert False, "Expected TypeError for non‑bool input"
