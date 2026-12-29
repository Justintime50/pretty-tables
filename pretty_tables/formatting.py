import unicodedata
from typing import (
    Any,
)


class Colors:
    """A collection of colors and formatters you can use to customize
    the output of your pretty table.
    """

    # Colors
    black = "\033[90m"
    blue = "\033[94m"
    cyan = "\033[96m"
    green = "\033[92m"
    purple = "\033[95m"
    red = "\033[91m"
    white = "\033[97m"
    yellow = "\033[93m"

    # Formatting
    bold = "\033[1m"
    reset = "\033[0m"  # Resets all text formatting
    underline = "\033[4m"
    none = "\033[0m"  # Same as `reset`


def _display_width(text: str) -> int:
    """Return the number of terminal columns a string occupies.

    East Asian wide and fullwidth characters take two columns, combining marks,
    format characters and emoji modifiers take none, and a variation selector-16
    makes the preceding character render as a two-column emoji.
    """
    width = 0
    previous_width = 0
    for char in text:
        if char == "\ufe0f":
            # Variation selector-16 switches the preceding character to emoji presentation
            width += 2 - previous_width if previous_width == 1 else 0
            previous_width = 0
        elif unicodedata.category(char) in ("Mn", "Me", "Cf") or "\U0001f3fb" <= char <= "\U0001f3ff":
            continue
        else:
            previous_width = 2 if unicodedata.east_asian_width(char) in ("W", "F") else 1
            width += previous_width

    return width


def _pad(text: str, width: int) -> str:
    """Pad a string with trailing spaces until it occupies the given display width."""
    return text + " " * (width - _display_width(text))


def _format_table(table: list[Any], colors: list[str] | None = None, truthy: int | None = None) -> str:
    """Take table data and format it into a pretty table.

    This includes adding lines for columns and uniform spacing. Column widths are
    measured by display width, and cells containing newlines span multiple lines.

    Args:
        - table: The list defining the table to be formatted.
        - colors: A list of Colors for each column. If truthy is not None, colors should
        be set to None, or a list of colors length 2, where the first color is to be used for
        true values and the second color is to be used for false values.
        - truthy: Index of the column to be compared for truthy values. If truthy is not None
        truth comparison will override all other formats.
    """
    complete_table = []
    table_left_border = "| "
    table_column_divider = " | "
    table_right_border = " |"
    table_header_divider = "-"
    cell_lines = [[str(item).replace("\r\n", "\n").split("\n") for item in line] for line in table]
    col_widths = [max(_display_width(part) for cell in column for part in cell) for column in zip(*cell_lines)]

    for line_number, line in enumerate(cell_lines):
        if line_number == 1:
            # Add horizontal separator between headers and rows
            complete_table.append(
                table_left_border
                + table_column_divider.join(table_header_divider * width for width in col_widths)
                + table_right_border
            )

        if truthy is not None:
            # Check that the truthy column exists
            valid_truthy_values = isinstance(truthy, int) and 0 <= truthy < len(line)
            if not valid_truthy_values:
                raise ValueError(f"The column specified for truthy values does not exist. Column: {truthy}")

            # Use default truthy colors if no colors are specified.
            truthy_color = colors[0] if colors else Colors.green
            non_truthy_color = colors[1] if colors else Colors.red

            prefixes = [
                f"{'' if line_number == 0 else truthy_color if bool(table[line_number][truthy]) else non_truthy_color}"
            ] * len(line)
            suffix = Colors.reset
        elif not truthy and colors is not None:
            # Set custom colors
            prefixes = [colors[i] if len(colors) > i else Colors.none for i in range(len(line))]
            suffix = Colors.reset
        else:
            # No custom variables set, generate vanilla table
            prefixes = [""] * len(line)
            suffix = ""

        # Render each line of a multiline row, padding cells that have fewer lines
        for visual_line in range(max(len(cell) for cell in line)):
            complete_table.append(
                table_left_border
                + table_column_divider.join(
                    f"{prefixes[i]}{_pad(cell[visual_line] if visual_line < len(cell) else '', col_widths[i])}{suffix}"
                    for i, cell in enumerate(line)
                )
                + table_right_border
            )

    formatted_table = "\n".join(complete_table)

    return formatted_table
