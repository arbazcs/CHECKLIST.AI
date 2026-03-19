from checklist import generate_checklist


def test_generate_checklist_format():
    output = generate_checklist("Launch a personal portfolio website")

    assert output.startswith("Goal: Launch a personal portfolio website")
    assert "\n\nChecklist:\n1." in output
    assert "Priority: High" in output
    assert "Est:" in output


def test_generate_checklist_requires_goal():
    try:
        generate_checklist("   ")
    except ValueError as exc:
        assert "must not be empty" in str(exc)
    else:
        raise AssertionError("Expected ValueError for empty goal")
