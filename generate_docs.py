import inspect
import re
import textwrap
from typing import Any
import typing

from htpy_htmx import hx, ext, _types
from types import FunctionType, ModuleType

from inspect import Parameter, getmembers, isfunction, signature

import mkdocs_gen_files

MAX_WIDTH = 88


def document_module(name: str, module: ModuleType, exclude: list[str] | None = None) -> None:
    exclude = exclude or []
    functions = [f for f in getmembers(module, isfunction) if f[0] not in exclude]
    module_name = module.__name__.split(".")[-1]
    with mkdocs_gen_files.open(f"{name}.md", "w") as f:
        print(f"#{name}", file=f)
        for func in functions:
            print(func_def(module_name, func), file=f)


def document_module_per_func(
    name: str, module: ModuleType, exclude: list[str] | None = None
) -> None:
    exclude = exclude or []
    functions = [f for f in getmembers(module, isfunction) if f[0] not in exclude]
    for func in functions:
        with mkdocs_gen_files.open(f"{func[0]}.md", "w") as f:
            print(f"#hx.{func[0]}", file=f)
            print(func_def("", func), file=f)


def document_types(name: str, module: ModuleType, types: list[str]) -> None:
    with mkdocs_gen_files.open(f"{name}.md", "w") as f:
        print(f"#{name}", file=f)
        print(typealiases_doc(module, types), file=f)


def func_def(module_name: str, func: tuple[str, FunctionType]) -> str:
    name, f = func

    header = f"## {module_name}.{name} <small>(hx-{name.replace('_', '-')})</small>"

    # Documentation
    doc = format_docstring(f)

    signature_ = f"hx.{name}{format_signature(f)}"

    return f"""
{header}

```python
{signature_}

```
{doc}
"""


URL_PATTERN = re.compile(r"(?<![\w\"'=\[(])https?://[^\s<>]+")


def format_docstring(func: FunctionType) -> str:
    doc = inspect.getdoc(func)

    if not doc:
        return "_No documentation available._"

    lines = textwrap.dedent(doc).strip().splitlines()

    result = []
    section = None
    example_lines: list[str] = []

    admoniums = (
        "Note",
        "Abstract",
        "Info",
        "Tip",
        "Success",
        "Question",
        "Warning",
        "Failure",
        "Danger",
        "Bug",
        "Example",
        "Quote",
    )

    for line in lines:
        stripped = line.strip()

        # Section headers
        if stripped in ("Args:", "Arguments:"):
            result.extend(format_examples(example_lines))
            example_lines = []
            section = "args"
            result.append("### Parameters")
            continue

        if stripped == "Examples:":
            result.extend(format_examples(example_lines))
            example_lines = []
            section = "examples"
            result.append("### Examples")
            continue

        if stripped in ("See Also:", "See also:"):
            result.extend(format_examples(example_lines))
            example_lines = []
            section = "see_also"
            result.append("### See also")
            continue

        # Parameters
        if section == "args":
            match = re.match(r"(\w+):\s*(.*)", stripped)

            if match:
                name, description = match.groups()
                result.append(f"- **{name}**: {description}")
            elif stripped:
                result.append(f"  {stripped}")

            continue

        # Examples
        if section == "examples":
            if stripped.startswith(">>>"):
                example_lines.append(stripped)
            elif stripped.startswith("..."):
                example_lines.append(stripped)
            elif stripped.startswith("<"):
                example_lines.append(stripped)
            elif stripped:
                example_lines.append(stripped)

            continue

        # See Also and ordinary Markdown
        if section == "see_also":
            if stripped:
                result.append(f"- {stripped}")
            continue

        for admonium in admoniums:
            line = line.replace(f"{admonium}:", f"!!! {admonium}")

        result.append(line)

    result.extend(format_examples(example_lines))

    return "\n".join(result)


def format_examples(lines: list[str]) -> list[str]:
    code: list[str] = []
    output: list[str] = []
    examples: list[str] = []

    def flush() -> None:
        if not code:
            return

        example = len(examples) + 1

        parts = [
            f"**Example {example}**",
            "",
            "Python:",
            "```python",
            *code,
            "```",
        ]

        if output:
            parts.extend(
                [
                    "",
                    "Generated HTML:",
                    "```html",
                    *output,
                    "```",
                ]
            )

        examples.append("\n".join(parts))
        code.clear()
        output.clear()

    for line in lines:
        stripped = line.strip()

        if stripped.startswith(">>>"):
            flush()
            code.append(stripped[4:])
        elif stripped.startswith("..."):
            code.append(stripped[4:])
        elif stripped.startswith("<") and code:
            output.append(stripped)
        elif stripped:
            output.append(stripped)

    flush()

    return examples


def format_annotation(annotation: Any) -> str:
    if annotation is Parameter.empty:
        return ""

    if isinstance(annotation, str):
        return annotation

    return str(annotation).replace("typing.", "")


def format_signature(func: FunctionType, max_width: int = MAX_WIDTH) -> str:
    sig = signature(func, eval_str=False)

    parameters = []

    for param in sig.parameters.values():
        annotation = format_annotation(param.annotation)

        parameter = param.name

        if param.kind == Parameter.VAR_POSITIONAL:
            parameter = f"*{parameter}"
        elif param.kind == Parameter.VAR_KEYWORD:
            parameter = f"**{parameter}"

        if annotation:
            parameter += f": {annotation}"

        if param.default is not Parameter.empty:
            parameter += f" = {param.default!r}"

        parameters.append(parameter)

    return_annotation = format_annotation(sig.return_annotation)

    result = f"({', '.join(parameters)})"

    if return_annotation:
        result += f" -> {return_annotation}"

    if len(result) > max_width:
        result = "(\n" + "\n".join(f"    {param}," for param in parameters) + "\n)"

        if return_annotation:
            result += f" -> {return_annotation}"

    return result


def format_type(annotation: Any, indent: int = 0, max_width: int = MAX_WIDTH) -> str:
    prefix = " " * indent

    origin = typing.get_origin(annotation)
    args = typing.get_args(annotation)

    # Literal["a", "b", ...]
    if origin is typing.Literal:
        parts = [repr(arg) for arg in args]
        single_line = f"Literal[{', '.join(parts)}]"

        if len(prefix) + len(single_line) <= max_width:
            return single_line

        return (
            "Literal[\n"
            + ",\n".join(f"{prefix}    {part}" for part in parts)
            + ",\n"
            + prefix
            + "]"
        )

    # Union / |
    if origin in (typing.Union, getattr(typing, "UnionType", object())):
        parts = [format_type(arg, indent + 4, max_width) for arg in args]

        single_line = " | ".join(parts)

        if len(prefix) + len(single_line) <= max_width:
            return single_line

        return "(\n" + "\n".join(f"{prefix}    {part}" for part in parts) + f"\n{prefix})"

    # Built-in and regular types
    if isinstance(annotation, type):
        return annotation.__name__

    return str(annotation).replace("typing.", "")


def typealias_def(module: ModuleType, name: str, max_width: int = MAX_WIDTH) -> str:
    alias = getattr(module, name)
    definition = format_type(alias, max_width=max_width)

    return f"""### `{name}`

```python
{name} = {definition}
```
"""


def typealiases_doc(module: ModuleType, types: list[str]) -> str:
    return "\n".join(typealias_def(module, name) for name in types)


document_module("htmx", hx, exclude=["overload"])
document_module("extensions", ext)
document_types("types", _types, ["_swap_style", "_selector", "_event", "_htmx_events"])
