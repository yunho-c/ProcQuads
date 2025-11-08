def test_version_available():
    import procquads

    assert isinstance(procquads.__version__, str)
    assert procquads.__version__

