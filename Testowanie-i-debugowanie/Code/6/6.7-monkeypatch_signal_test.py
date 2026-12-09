import samodzielna_symulacja_sygnalu as signal

def test_strong_signal(monkeypatch):
    monkeypatch.setattr(signal, "draw_level", lambda: 4)
    assert signal.signal_status() == "silny"
