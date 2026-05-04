import pytest
from utils import transform
from pipeline import run_pipeline
from analyzer import analyze

def test_process_data_in_utils():
    from utils import process_data
    result = process_data([1, 2, 3])
    assert result == [2, 4, 6]

def test_transform_uses_utils():
    result = transform([1, 2, 3])
    assert result == [2, 4, 6]

def test_pipeline_uses_utils():
    result = run_pipeline([1, 2, 3])
    assert result == [2, 4, 6]

def test_analyzer_uses_utils():
    result = analyze([1, 2, 3])
    assert result == 12

def test_core_empty():
    import core
    assert not hasattr(core, 'process_data')
