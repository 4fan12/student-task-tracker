def valid_grade(x):
    """Baho 0-100 oralig'idagi butun son ekanini tekshiradi (bool qabul qilinmaydi)."""
    return isinstance(x, int) and not isinstance(x, bool) and 0 <= x <= 100
