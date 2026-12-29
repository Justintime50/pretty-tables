import pytest

import pretty_tables


def test_create_table_with_colors(headers, rows, colors):
    output = pretty_tables.create(
        headers=headers,
        rows=rows,
        empty_cell_placeholder="No data",
        colors=colors,
    )

    # fmt: off
    assert output == (
        '| \x1b[94mID\x1b[0m | \x1b[95mName  \x1b[0m | \x1b[1mOccupation       \x1b[0m | \x1b[92mEmployed\x1b[0m |\n'
        '| -- | ------ | ----------------- | -------- |\n'
        '| \x1b[94m1 \x1b[0m | \x1b[95mJustin\x1b[0m | \x1b[1mSoftware Engineer\x1b[0m | \x1b[92mTrue    \x1b[0m |\n'
        '| \x1b[94m2 \x1b[0m | \x1b[95mMisty \x1b[0m | \x1b[1mReceptionist     \x1b[0m | \x1b[92mFalse   \x1b[0m |\n'
        '| \x1b[94m3 \x1b[0m | \x1b[95mJohn  \x1b[0m | \x1b[1mNo data          \x1b[0m | \x1b[92mFalse   \x1b[0m |'
    )
    # fmt: on


def test_create_table_with_colors_partial(headers, rows, colors_partial):
    """Tests that we can use `Colors.none` inbetween other colors as well as use the default color
    when our colors list doesn't match the length of the data.
    """
    output = pretty_tables.create(
        headers=headers,
        rows=rows,
        empty_cell_placeholder="No data",
        colors=colors_partial,
    )

    # fmt: off
    assert output == (
        '| \x1b[94mID\x1b[0m | \x1b[0mName  \x1b[0m | \x1b[95mOccupation       \x1b[0m | \x1b[0mEmployed\x1b[0m |\n'
        '| -- | ------ | ----------------- | -------- |\n'
        '| \x1b[94m1 \x1b[0m | \x1b[0mJustin\x1b[0m | \x1b[95mSoftware Engineer\x1b[0m | \x1b[0mTrue    \x1b[0m |\n'
        '| \x1b[94m2 \x1b[0m | \x1b[0mMisty \x1b[0m | \x1b[95mReceptionist     \x1b[0m | \x1b[0mFalse   \x1b[0m |\n'
        '| \x1b[94m3 \x1b[0m | \x1b[0mJohn  \x1b[0m | \x1b[95mNo data          \x1b[0m | \x1b[0mFalse   \x1b[0m |'
    )
    # fmt: on


def test_create_table_with_default_truthy(headers, rows):
    output = pretty_tables.create(
        headers=headers,
        rows=rows,
        empty_cell_placeholder="No data",
        truthy=3,
    )

    # fmt: off
    assert output == (
        '| ID\x1b[0m | Name  \x1b[0m | Occupation       \x1b[0m | Employed\x1b[0m |\n'
        '| -- | ------ | ----------------- | -------- |\n'
        '| \x1b[92m1 \x1b[0m | \x1b[92mJustin\x1b[0m | \x1b[92mSoftware Engineer\x1b[0m | \x1b[92mTrue    \x1b[0m |\n'
        '| \x1b[91m2 \x1b[0m | \x1b[91mMisty \x1b[0m | \x1b[91mReceptionist     \x1b[0m | \x1b[91mFalse   \x1b[0m |\n'
        '| \x1b[91m3 \x1b[0m | \x1b[91mJohn  \x1b[0m | \x1b[91mNo data          \x1b[0m | \x1b[91mFalse   \x1b[0m |'
    )
    # fmt: on


def test_create_table_with_custom_truthy_colors(headers, rows):
    output = pretty_tables.create(
        headers=headers,
        rows=rows,
        empty_cell_placeholder="No data",
        colors=[pretty_tables.Colors.cyan, pretty_tables.Colors.purple],
        truthy=3,
    )

    # fmt: off
    assert output == (
        '| ID\x1b[0m | Name  \x1b[0m | Occupation       \x1b[0m | Employed\x1b[0m |\n'
        '| -- | ------ | ----------------- | -------- |\n'
        '| \x1b[96m1 \x1b[0m | \x1b[96mJustin\x1b[0m | \x1b[96mSoftware Engineer\x1b[0m | \x1b[96mTrue    \x1b[0m |\n'
        '| \x1b[95m2 \x1b[0m | \x1b[95mMisty \x1b[0m | \x1b[95mReceptionist     \x1b[0m | \x1b[95mFalse   \x1b[0m |\n'
        '| \x1b[95m3 \x1b[0m | \x1b[95mJohn  \x1b[0m | \x1b[95mNo data          \x1b[0m | \x1b[95mFalse   \x1b[0m |'
    )
    # fmt: on


def test_create_table_with_default_truthy_bad_column_index(headers, rows):
    with pytest.raises(ValueError) as exc:
        _ = pretty_tables.create(
            headers=headers,
            rows=rows,
            empty_cell_placeholder="No data",
            truthy="bad",
        )

    assert "The column specified for truthy values does not exist. Column: bad" in str(exc.value)


def test_create_table_with_default_truthy_out_of_range_column(headers, rows):
    with pytest.raises(ValueError) as exc:
        _ = pretty_tables.create(
            headers=headers,
            rows=rows,
            empty_cell_placeholder="No data",
            truthy=5,
        )

    assert "The column specified for truthy values does not exist. Column: 5" in str(exc.value)


def test_create_table_with_truthy_first_column():
    output = pretty_tables.create(
        headers=["A", "B"],
        rows=[[True, "x"], [False, "y"]],
        colors=[pretty_tables.Colors.cyan, pretty_tables.Colors.purple],
        truthy=0,
    )

    reset = pretty_tables.Colors.reset
    cyan = pretty_tables.Colors.cyan
    purple = pretty_tables.Colors.purple
    assert output.splitlines() == [
        f"| A    {reset} | B{reset} |",
        "| ----- | - |",
        f"| {cyan}True {reset} | {cyan}x{reset} |",
        f"| {purple}False{reset} | {purple}y{reset} |",
    ]


def test_create_table_with_wide_unicode():
    """Tests that wide CJK characters, emoji, combining marks and emoji selectors align by display width."""
    output = pretty_tables.create(
        headers=["City", "Status"],
        rows=[
            ["東京", "🚀 Launch"],
            ["日本語テスト", "❤️ Done"],
            ["cafe\u0301", "Osaka"],
        ],
    )

    assert output.splitlines() == [
        "| City         | Status    |",
        "| ------------ | --------- |",
        "| 東京         | 🚀 Launch |",
        "| 日本語テスト | ❤️ Done   |",
        "| cafe\u0301         | Osaka     |",
    ]


def test_create_table_with_multiline_cells():
    """Tests that multiline cells, including CRLF line endings and multiline headers, render across multiple lines."""
    output = pretty_tables.create(
        headers=["Task", "Notes\nDetails"],
        rows=[
            ["Deploy", "Line 1\r\nLine 2"],
            ["Release", "First\nSecond\nThird"],
            ["Review", "Single line"],
        ],
    )

    assert output.splitlines() == [
        "| Task    | Notes       |",
        "|         | Details     |",
        "| ------- | ----------- |",
        "| Deploy  | Line 1      |",
        "|         | Line 2      |",
        "| Release | First       |",
        "|         | Second      |",
        "|         | Third       |",
        "| Review  | Single line |",
    ]


def test_create_table_with_multiline_colors():
    output = pretty_tables.create(
        headers=["City", "Status"],
        rows=[["東京", "🚀 Launch\n🎉 Done"]],
        colors=[pretty_tables.Colors.blue, pretty_tables.Colors.green],
    )

    blue = pretty_tables.Colors.blue
    green = pretty_tables.Colors.green
    reset = pretty_tables.Colors.reset
    assert output.splitlines() == [
        f"| {blue}City{reset} | {green}Status   {reset} |",
        "| ---- | --------- |",
        f"| {blue}東京{reset} | {green}🚀 Launch{reset} |",
        f"| {blue}    {reset} | {green}🎉 Done  {reset} |",
    ]


def test_create_table_with_multiline_truthy():
    output = pretty_tables.create(
        headers=["Done", "Task"],
        rows=[[True, "Build\nTest"], [False, "Ship"]],
        truthy=0,
    )

    green = pretty_tables.Colors.green
    red = pretty_tables.Colors.red
    reset = pretty_tables.Colors.reset
    assert output.splitlines() == [
        f"| Done {reset} | Task {reset} |",
        "| ----- | ----- |",
        f"| {green}True {reset} | {green}Build{reset} |",
        f"| {green}     {reset} | {green}Test {reset} |",
        f"| {red}False{reset} | {red}Ship {reset} |",
    ]
