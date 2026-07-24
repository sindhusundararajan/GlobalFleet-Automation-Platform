def test_dispatch_created_in_database(managed_dispatch_lifecycle, db_cursor):
    dispatch_id = managed_dispatch_lifecycle.get("id")
    expected_name = "GlobalFleet Automated Test Dispatch"

    db_cursor.execute(
        "SELECT name, status FROM dispatches WHERE id = %s", (dispatch_id,))
    result = db_cursor.fetchone()

    assert result is not None, f"No dispatch found in DB for id {dispatch_id}"
    assert result[0] == expected_name, f"Expected name '{expected_name}', got '{result[0]}'"
