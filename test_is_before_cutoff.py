from app.rules import HELPERS


def _f():
    assert 'is_before_cutoff' in HELPERS, 'helper is_before_cutoff is not registered'
    return HELPERS['is_before_cutoff']['fn']


def test_is_before_cutoff_example_0():
    assert _f()(**{'delivery_day': 1, 'change_day': 0, 'change_hour': 17}) == True

def test_is_before_cutoff_example_1():
    assert _f()(**{'delivery_day': 1, 'change_day': 0, 'change_hour': 18}) == False

def test_is_before_cutoff_example_2():
    assert _f()(**{'delivery_day': 3, 'change_day': 2, 'change_hour': 17}) == True

def test_is_before_cutoff_example_3():
    assert _f()(**{'delivery_day': 5, 'change_day': 4, 'change_hour': 19}) == False


# --- examiner's edge cases ---
def test_tuesday_day_before_cutoff_is_true():
    assert _f()(delivery_day=1, change_day=-1, change_hour=0) is True


def test_tuesday_cutoff_day_before_hour_is_true():
    assert _f()(delivery_day=1, change_day=0, change_hour=17) is True


def test_tuesday_cutoff_day_exact_hour_is_false():
    assert _f()(delivery_day=1, change_day=0, change_hour=18) is False


def test_tuesday_cutoff_day_after_hour_is_false():
    assert _f()(delivery_day=1, change_day=0, change_hour=19) is False


def test_tuesday_day_after_cutoff_is_false():
    assert _f()(delivery_day=1, change_day=1, change_hour=0) is False


def test_thursday_day_before_cutoff_is_true():
    assert _f()(delivery_day=3, change_day=1, change_hour=0) is True


def test_thursday_cutoff_day_before_hour_is_true():
    assert _f()(delivery_day=3, change_day=2, change_hour=17) is True


def test_thursday_cutoff_day_exact_hour_is_false():
    assert _f()(delivery_day=3, change_day=2, change_hour=18) is False


def test_thursday_cutoff_day_after_hour_is_false():
    assert _f()(delivery_day=3, change_day=2, change_hour=19) is False


def test_thursday_day_after_cutoff_is_false():
    assert _f()(delivery_day=3, change_day=3, change_hour=0) is False


def test_saturday_day_before_cutoff_is_true():
    assert _f()(delivery_day=5, change_day=3, change_hour=0) is True


def test_saturday_cutoff_day_before_hour_is_true():
    assert _f()(delivery_day=5, change_day=4, change_hour=17) is True


def test_saturday_cutoff_day_exact_hour_is_false():
    assert _f()(delivery_day=5, change_day=4, change_hour=18) is False


def test_saturday_cutoff_day_after_hour_is_false():
    assert _f()(delivery_day=5, change_day=4, change_hour=19) is False


def test_saturday_day_after_cutoff_is_false():
    assert _f()(delivery_day=5, change_day=5, change_hour=0) is False


def test_zero_hour_before_cutoff_is_true():
    # Tuesday cutoff day with hour exactly zero (well before 18)
    assert _f()(delivery_day=1, change_day=0, change_hour=0) is True


def test_zero_hour_on_day_after_cutoff_is_false():
    # Thursday delivery, change made on Friday (day after) at hour zero
    assert _f()(delivery_day=3, change_day=3, change_hour=0) is False
