from __future__ import annotations
import json
from typing import Literal, Any, overload
from htpy import Element
from ._types import _swap_style, _selector, _event, _htmx_events

partial = Element("hx-partial")


def get(url: str, *, inherited: bool = False) -> dict[str, str]:
    """Issues GET request to specified URL.

    Args:
        url: The url to issue a get request to.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.get("some-url/"))
    <div hx-get="some-url/"></div>

    >>> h.div(hx.get("some-url/", inherited=True))
    <div hx-get:inherited="some-url/"></div>

    See Also:
        [view hx-get in htmx documentation](https://four.htmx.org/reference/attributes/hx-get)
    """
    return {f"hx-get{':inherited' if inherited else ''}": url}


def post(url: str, *, inherited: bool = False) -> dict[str, str]:
    """Issues POST request to specified URL.

    Args:
        url: The url to issue a post request to.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.post("some-url/"))
    <div hx-post="some-url/"></div>

    >>> h.div(hx.post("some-url/", inherited=True))
    <div hx-post:inherited="some-url/"></div>

    See Also:
        [view hx-post in htmx documentation](https://four.htmx.org/reference/attributes/hx-post)
    """
    return {f"hx-post{':inherited' if inherited else ''}": url}


def put(url: str, *, inherited: bool = False) -> dict[str, str]:
    """Issues PUT request to specified URL.

    Args:
        url: The url to issue a put request to.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.put("some-url/"))
    <div hx-put="some-url/"></div>

    >>> h.div(hx.put("some-url/", inherited=True))
    <div hx-put:inherited="some-url/"></div>

    See Also:
        [view hx-put in htmx documentation](https://four.htmx.org/reference/attributes/hx-put)
    """
    return {f"hx-put{':inherited' if inherited else ''}": url}


def patch(url: str, *, inherited: bool = False) -> dict[str, str]:
    """Issues PATCH request to specified URL.

    Args:
        url: The url to issue a patch request to.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.patch("some-url/"))
    <div hx-patch="some-url/"></div>

    >>> h.div(hx.patch("some-url/", inherited=True))
    <div hx-patch:inherited="some-url/"></div>

    See Also:
        [view hx-patch in htmx documentation](https://four.htmx.org/reference/attributes/hx-patch)
    """
    return {f"hx-patch{':inherited' if inherited else ''}": url}


def delete(url: str, *, inherited: bool = False) -> dict[str, str]:
    """Issues DELETE request to specified URL.

    Args:
        url: The url to issue a delete request to.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.delete("some-url/"))
    <div hx-delete="some-url/"></div>

    >>> h.div(hx.delete("some-url/", inherited=True))
    <div hx-delete:inherited="some-url/"></div>

    See Also:
        [view hx-delete in htmx documentation](https://four.htmx.org/reference/attributes/hx-delete)
    """
    return {f"hx-delete{':inherited' if inherited else ''}": url}


def query(url: str, *, inherited: bool = False) -> dict[str, str]:
    """Issues QUERY request to specified URL.

    Args:
        url: The url to issue a query request to.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.query("some-url/"))
    <div hx-query="some-url/"></div>

    >>> h.div(hx.query("some-url/", inherited=True))
    <div hx-query:inherited="some-url/"></div>

    See Also:
        [view hx-query in htmx documentation](https://four.htmx.org/reference/attributes/hx-query)
    """
    return {f"hx-query{':inherited' if inherited else ''}": url}


# TODO: document better
def trigger_event(
    event: _event,
    *,
    filter: str = "",
    once: bool = False,
    changed: bool = False,
    delay: str = "",
    throttle: str = "",
    from_: _selector = "",
    target: _selector = "",
    prevent: bool = False,
    stop: bool = False,
    consume: bool = False,
    halt: bool = False,
    capture: bool = False,
    passive: bool = False,
) -> str:
    """Helper function to generate event syntax for hx-trigger.

    Examples:

    >>> h.div(hx.trigger(hx.trigger_event("keyup", filter="key==Enter"), "click"))
    <div hx-trigger="keyup[key==Enter], click"></div>

    """
    text: str = event
    if filter:
        text += f"[{filter}]"
    if once:
        text += " once"
    if changed:
        text += " changed"
    if delay:
        text += f" delay:{delay}"
    if throttle:
        text += f" throttle:{throttle}"
    if from_:
        text += f" from:{from_}"
    if target:
        text += f" target:{target}"
    if prevent:
        text += " prevent"
    if stop:
        text += " stop"
    if consume:
        text += " consume"
    if halt:
        text += " halt"
    if capture:
        text += " capture"
    if passive:
        text += " passive"
    return text


def trigger(*event: _event, inherited: bool = False) -> dict[str, str]:
    """Controls when element issues requests.

    Args:
        event: A number of positional arguments with the events as strings.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.trigger("click"))
    <div hx-trigger="click"></div>

    >>> h.div(hx.trigger("click, keyup[key=='Enter']"))
    <div hx-trigger="click, keyup[key==&#39;Enter&#39;]"></div>

    See Also:
        [view hx-trigger in htmx documentation](https://four.htmx.org/reference/attributes/hx-trigger)
    """
    return {f"hx-trigger{':inherited' if inherited else ''}": ", ".join(event)}


# TODO: document better
def swap(
    style: _swap_style,
    *,
    transition: bool | None = None,
    swap: str = "",
    settle: str = "",
    ignoreTitle: bool | None = None,
    scroll: Literal["top", "bottom"] | str = "",
    scrollTarget: str = "",
    show: Literal["top", "bottom", "none"] | str = "",
    showTarget: str = "",
    focusScroll: bool | None = None,
    target: str = "",
    strip: bool | None = None,
    swapEmpty: bool | None = None,
    inherited: bool = False,
) -> dict[str, str]:
    """Controls how response is inserted.

    https://four.htmx.org/reference/attributes/hx-swap
    """
    text: str = style
    if transition is not None:
        text += f" transition:{str(transition).lower()}"
    if swap:
        text += f" swap:{swap}"
    if settle:
        text += f" settle:{settle}"
    if ignoreTitle is not None:
        text += f" ignoreTitle:{str(ignoreTitle).lower()}"
    if scroll:
        text += f" scroll:{scroll}"
    if scrollTarget:
        text += f" scrollTarget:{scrollTarget}"
    if show:
        text += f" show:{show}"
    if showTarget:
        text += f" showTarget:{showTarget}"
    if focusScroll is not None:
        text += f" focusScroll:{str(focusScroll).lower()}"
    if target:
        text += f" target:{target}"
    if strip is not None:
        text += f" strip:{str(strip).lower()}"
    if swapEmpty is not None:
        text += f" swapEmpty:{str(swapEmpty).lower()}"
    return {f"hx-swap{':inherited' if inherited else ''}": text}


# TODO: document better
def morph_skip(*, inherited: bool = False) -> dict[str, bool]:
    """Skip morphing with attributes and children"""
    return {f"hx-morph-skip{':inherited' if inherited else ''}": True}


# TODO: document better
def morph_skip_children(*, inherited: bool = False) -> dict[str, bool]:
    """Skip morphing with children only; attributes still morph"""
    return {f"hx-morph-skip-children{':inherited' if inherited else ''}": True}


def target(selector: _selector, *, inherited: bool = False) -> dict[str, str]:
    """Controls where response is inserted.

    Args:
        selector: An [extended CSS selector](https://four.htmx.org/docs/#targeting-with-extended-selectors).
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.target("#some-button"))
    <div hx-target="#some-button"></div>

    >>> h.div(hx.target("closest form"))
    <div hx-target="closest form"></div>

    See Also:
        [view hx-target in htmx documentation](https://four.htmx.org/reference/attributes/hx-target)
    """
    return {f"hx-target{':inherited' if inherited else ''}": selector}


def select(selector: _selector, *, inherited: bool = False) -> dict[str, str]:
    """Controls which response part is inserted.

    Args:
        selector: An CSS selector matched against the response.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.select("#some-button"))
    <div hx-select="#some-button"></div>

    See Also:
        [view hx-select in htmx documentation](https://four.htmx.org/reference/attributes/hx-select)
    """
    return {f"hx-select{':inherited' if inherited else ''}": selector}


def on(
    event: _event | _htmx_events = "", js: str = "", *, inherited: bool = False
) -> dict[str, str]:
    """Runs inline JavaScript when event fires.

    Args:
        selector: An CSS selector matched against the response.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.select("#some-button"))
    <div hx-select="#some-button"></div>

    See Also:
        [view hx-select in htmx documentation](https://four.htmx.org/reference/attributes/hx-select)

    https://four.htmx.org/reference/attributes/hx-on
    """
    return {f"hx-on{':' + event if event else ''}{':inherited' if inherited else ''}": js}


class JS:
    """Used to mark strings as js expressions for use in hx-vals and hx-headers."""

    start = "HXJS-start:"
    end = ":HXJS-end"

    def __init__(self, value: str) -> None:
        self.value = value

    def __repr__(self) -> str:
        return f"{JS.start}{self.value}{JS.end}"

    def __str__(self) -> str:
        return self.value


class _HTMXJSONEncoder(json.JSONEncoder):
    def default(self, o: Any) -> Any:
        if isinstance(o, JS):
            return repr(o)
        return super().default(o)

    def encode(self, o: Any) -> str:
        string: str = super().encode(o)
        string = string.replace(f'"{JS.start}', "").replace(f'{JS.end}"', "")
        return string


def vals(
    data: dict[str, Any], *, js: bool = False, append: bool = False, inherited: bool = False
) -> dict[str, str]:
    """Adds values to request parameters.

    Note:
        The output will be escaped to prevent javascript from being injected.
        To use javascript expressions, wrap your data in `hx.JS()` and pass js=True.

    Args:
        data: A json-serializable dict of data.
        append: You can use append=True to inherit parent values for inclusion and add additional values.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.vals({"some-data": [1, 2, 3], "title": "Home"}))
    <div hx-vals="{&#34;some-data&#34;: [1, 2, 3], &#34;title&#34;: &#34;Home&#34;}"></div>

    >>> h.div(hx.vals({"some-data": [1, 2, 3], "title": hx.JS("get_title()")}, js=True))
    <div hx-vals="js:{&#34;some-data&#34;: [1, 2, 3], &#34;title&#34;: get_title()}"></div>

    See Also:
        [view hx-vals in htmx documentation](https://four.htmx.org/reference/attributes/hx-vals)
    """
    data_string = json.dumps(data, cls=_HTMXJSONEncoder)
    return {
        f"hx-vals{':append' if append else ''}{':inherited' if inherited else ''}": f"{'js:' if js else ''}{data_string}"
    }


def include(
    selector: _selector, *, append: bool = False, inherited: bool = False
) -> dict[str, str]:
    """Includes additional element values in request.

    Args:
        selector: An [extended CSS selector](https://four.htmx.org/docs/#targeting-with-extended-selectors).
        append: You can use append=True to inherit parent values for inclusion and add additional values.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.include("#some-div"))
    <div hx-include="#some-div"></div>

    >>> h.div(hx.include("#some-div", append=True))
    <div hx-include:append="#some-div"></div>

    See Also:
        [view hx-include in htmx documentation](https://four.htmx.org/reference/attributes/hx-include)
    """
    return {f"hx-include{':append' if append else ''}{':inherited' if inherited else ''}": selector}


def swap_oob(
    swap_style: _swap_style | bool = True, selector: str = "", *, inherited: bool = False
) -> dict[str, str]:
    """Marks response elements to swap into page by ID.

    Args:
        swap_style: What swap style to use (i.e. innerHTML, outerHTMl, innerMorph ...).
        selector: A CSS selector.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.swap_oob(True))
    <div hx-swap-oob="true"></div>

    >>> h.div(hx.swap_oob("innerHTML"))
    <div hx-swap-oob="innerHTML"></div>

    >>> h.div(hx.swap_oob("innerHTML", "#some-div"))
    <div hx-swap-oob="innerHTML:#some-div"></div>

    See Also:
        [view hx-swap-oob in htmx documentation](https://four.htmx.org/reference/attributes/hx-swap-oob)
    """
    if isinstance(swap_style, bool):
        style: str = str(swap_style).lower()
    else:
        style = str(swap_style)
    return {
        f"hx-swap-oob{':inherited' if inherited else ''}": f"{style}{':' + selector if selector else ''}"
    }


def select_oob(*selector: str, inherited: bool = False) -> dict[str, str]:
    """Picks response elements to swap into page by ID.

    Args:
        selector: A CSS selector.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.select_oob("#some-div"))
    <div hx-select-oob="#some-div"></div>

    See Also:
        [view hx-select-oob in htmx documentation](https://four.htmx.org/reference/attributes/hx-select-oob)
    """
    return {f"hx-select-oob{':inherited' if inherited else ''}": ", ".join(selector)}


def push_url(push: bool = True, *, inherited: bool = False) -> dict[str, str]:
    """Pushes URL into browser history.

    Args:
        replace: Whether url should be pushed.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.push_url())
    <div hx-push-url="true"></div>

    >>> h.div(hx.push_url(False))
    <div hx-push-url="false"></div>

    See Also:
        [view hx-push-url in htmx documentation](https://four.htmx.org/reference/attributes/hx-push-url)
    """
    return {f"hx-push-url{':inherited' if inherited else ''}": str(push).lower()}


def replace_url(replace: bool = True, *, inherited: bool = False) -> dict[str, str]:
    """Replaces current URL in browser history.

    Args:
        replace: Whether url should be replaced.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.replace_url())
    <div hx-replace-url="true"></div>

    >>> h.div(hx.replace_url(False))
    <div hx-replace-url="false"></div>

    See Also:
        [view hx-replace-url in htmx documentation](https://four.htmx.org/reference/attributes/hx-replace-url)
    """
    return {f"hx-replace-url{':inherited' if inherited else ''}": str(replace).lower()}


def headers(data: dict[str, Any], *, js: bool = False, inherited: bool = False) -> dict[str, str]:
    """Adds custom headers to request.

    Note:
        The output will be escaped to prevent javascript from being injected.
        To use javascript expressions, wrap your data in `hx.JS()` and pass js=True.

    Args:
        data: dict of the headers to add.
        js: If you wish for hx-headers to evaluate the values given, you can pass js=True.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.headers({"myHeader": "My Value"}))
    <div hx-headers="{&#34;myHeader&#34;: &#34;My Value&#34;}"></div>

    >>> h.div(hx.headers({"X-CSRF-Token": hx.JS("getCsrfToken()")}, js=True, inherited=True))
    <div hx-headers:inherited="js:{&#34;X-CSRF-Token&#34;: getCsrfToken()}"></div>

    See Also:
        [view hx-headers in htmx documentation](https://four.htmx.org/reference/attributes/hx-headers)
    """
    return {
        f"hx-headers{':inherited' if inherited else ''}": f"{'js:' if js else ''}{json.dumps(data, cls=_HTMXJSONEncoder)}"
    }


def encoding(
    encoding_string: str | Literal["application/x-www-form-urlencoded", "multipart/form-data"],
    *,
    inherited: bool = False,
) -> dict[str, str]:
    """Sets request encoding type.

    Args:
        encoding_string: The request encoding to use.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.encoding("application/x-www-form-urlencoded"))
    <div hx-encoding="application/x-www-form-urlencoded"></div>

    >>> h.div(hx.encoding("application/x-www-form-urlencoded", inherited=True))
    <div hx-encoding:inherited="application/x-www-form-urlencoded"></div>

    See Also:
        [view hx-encoding in htmx documentation](https://four.htmx.org/reference/attributes/hx-encoding)
    """
    return {f"hx-encoding{':inherited' if inherited else ''}": encoding_string}


def indicator(
    selector: _selector, *, append: bool = False, inherited: bool = False
) -> dict[str, str]:
    """Specifies loading indicator element.

    Args:
        selector: A CSS selector.
        append: Use append=True to keep parent indicators and add more selectors (the parent must expose its value with inherited=True).
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.indicator("#spinner"))
    <div hx-indicator="#spinner"></div>

    >>> h.div(hx.indicator("#spinner", append=True))
    <div hx-indicator:append="#spinner"></div>

    See Also:
        [view hx-indicator in htmx documentation](https://four.htmx.org/reference/attributes/hx-indicator)
    """
    return {
        f"hx-indicator{':append' if append else ''}{':inherited' if inherited else ''}": selector
    }


@overload
def boost(boost: bool, *, inherited: bool = False) -> dict[str, str]:
    pass


@overload
def boost(
    *,
    swap: _swap_style | str = "",
    target: _selector = "",
    select: _selector = "",
    inherited: bool = False,
) -> dict[str, str]:
    pass


# TODO: document better
def boost(
    boost: bool | None = None,
    *,
    swap: _swap_style | str = "",
    target: _selector = "",
    select: _selector = "",
    inherited: bool = False,
) -> dict[str, str]:
    """Converts links and forms to AJAX.

    https://four.htmx.org/reference/attributes/hx-boost
    """
    text = ""
    if swap:
        text += f"swap:{swap}"
    if target:
        text += f" target:{target}"
    if select:
        text += f" select:{select}"
    if boost is not None and text == "":
        text = str(boost).lower()
    return {f"hx-boost{':inherited' if inherited else ''}": text}


def sync(
    selector: _selector,
    strategy: Literal["drop", "abort", "replace", "queue first", "queue last", "queue all"],
    *,
    inherited: bool = False,
) -> dict[str, str]:
    """Synchronizes requests between elements.

    Args:
        selector: An [extended CSS selector](https://four.htmx.org/docs/#targeting-with-extended-selectors) specifying the synchronization element.
        strategy: The sync strategy.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.sync("closest form", "abort"))
    <div hx-sync="closest form:abort"></div>

    >>> h.div(hx.sync("this", "replace", inherited=True))
    <div hx-sync:inherited="this:replace"></div>

    See Also:
        [view hx-sync in htmx documentation](https://four.htmx.org/reference/attributes/hx-sync)
    """
    return {f"hx-sync{':inherited' if inherited else ''}": f"{selector}:{strategy}"}


def confirm(confirmation_prompt: str, *, inherited: bool = False) -> dict[str, str]:
    """Shows confirmation dialog before request.

    Args:
        confirmation_prompt: String message to user.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.confirm("save?"))
    <div hx-confirm="save?"></div>

    >>> h.div(hx.confirm("save?", inherited=True))
    <div hx-confirm:inherited="save?"></div>

    See Also:
        [view hx-confirm in htmx documentation](https://four.htmx.org/reference/attributes/hx-confirm)
    """
    return {f"hx-confirm{':inherited' if inherited else ''}": confirmation_prompt}


def validate(validate: bool = True, *, inherited: bool = False) -> dict[str, str]:
    """Validates before submitting request.

    Args:
        validate: bool to toggle if element should be validated before request.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.validate())
    <div hx-validate="true"></div>

    >>> h.div(hx.validate(False))
    <div hx-validate="false"></div>

    See Also:
        [view hx-validate in htmx documentation](https://four.htmx.org/reference/attributes/hx-validate)
    """
    return {f"hx-validate{':inherited' if inherited else ''}": str(validate).lower()}


def disable(*selector: _selector, merge: bool = False, inherited: bool = False) -> dict[str, str]:
    """Disables elements during request.

    Args:
        selector: An [extended CSS selector](https://four.htmx.org/docs/#targeting-with-extended-selectors).
        merge: Use merge=True to keep parent selectors and add more.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.disable("#some-button"))
    <div hx-disable="#some-button"></div>

    >>> h.div(hx.disable("#some-button", merge=True))
    <div hx-disable:merge="#some-button"></div>

    See Also:
        [view hx-disable in htmx documentation](https://four.htmx.org/reference/attributes/hx-disable)
    """
    return {
        f"hx-disable{':merge' if merge else ''}{':inherited' if inherited else ''}": ", ".join(
            selector
        )
    }


def ignore(*, inherited: bool = False) -> dict[str, bool]:
    """Disables htmx processing for element.

    Args:
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.ignore())
    <div hx-ignore></div>

    >>> h.div(hx.ignore(inherited=True))
    <div hx-ignore:inherited></div>

    See Also:
        [view hx-ignore in htmx documentation](https://four.htmx.org/reference/attributes/hx-ignore)
    """
    return {f"hx-ignore{':inherited' if inherited else ''}": True}


def preserve(*, inherited: bool = False) -> dict[str, bool]:
    """Preserves element during swaps.

    Args:
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.preserve())
    <div hx-preserve></div>

    >>> h.div(hx.preserve(inherited=True))
    <div hx-preserve:inherited></div>

    See Also:
        [view hx-preserve in htmx documentation](https://four.htmx.org/reference/attributes/hx-preserve)
    """
    return {f"hx-preserve{':inherited' if inherited else ''}": True}


# TODO: document better
def status(
    status_code: str | int,
    *,
    swap: _swap_style | None = None,
    target: _selector = "",
    select: _selector = "",
    push: bool | str = "",
    replace: bool | str = "",
    transition: bool | None = None,
    inherited: bool = False,
) -> dict[str, str]:
    """Handles responses differently by status code.

    https://four.htmx.org/reference/attributes/hx-status
    """
    text: str = ""
    if swap is not None:
        text += f"swap:{swap}"
    if target:
        text += f" target:{target}"
    if select:
        text += f" select:{select}"
    if push != "":
        if isinstance(push, bool):
            push = str(push).lower()
        text += f" push:{push}"
    if replace != "":
        if isinstance(replace, bool):
            replace = str(replace).lower()
        text += f" replace:{replace}"
    if transition is not None:
        text += f" transition:{str(transition).lower()}"
    return {f"hx-status:{status_code}{':inherited' if inherited else ''}": text}


def action(url: str, *, inherited: bool = False) -> dict[str, str]:
    """Specifies URL to receive request.

    Args:
        url: The url to issue requests to.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.action("some-url/"))
    <div hx-action="some-url/"></div>

    >>> h.div(hx.action("some-url/", inherited=True))
    <div hx-action:inherited="some-url/"></div>

    See Also:
        [view hx-action in htmx documentation](https://four.htmx.org/reference/attributes/hx-action)
    """
    return {f"hx-action{':inherited' if inherited else ''}": url}


def method(
    text: Literal["get", "post", "put", "patch", "delete", "query"], *, inherited: bool = False
) -> dict[str, str]:
    """Specifies HTTP method for request.

    Args:
        text: The http method to use.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.method("get"))
    <div hx-method="get"></div>

    >>> h.div(hx.method("get", inherited=True))
    <div hx-method:inherited="get"></div>

    See Also:
        [view hx-method in htmx documentation](https://four.htmx.org/reference/attributes/hx-method)
    """
    return {f"hx-method{':inherited' if inherited else ''}": text}


def config(
    *,
    timeout: str = "",
    credentials: Literal["omit", "same-origin", "include"] | str = "",
    cache: (
        Literal["default", "no-store", "no-cache", "reload", "force-cache", "only-if-cached"] | str
    ) = "",
    redirect: Literal["follow", "error", "manual"] | str = "",
    referrer: Literal["no-referrer"] | str = "",
    integrity: str = "",
    validate: bool | None = None,
    append: bool = False,
    inherited: bool = False,
) -> dict[str, str]:
    """Configures request behavior.

    The options map to the [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API).

    Args:
        timeout: Request timeout as a string (i.e. "1s" or "150ms").
        credentials: Fetch credentials mode.
        cache: Fetch cache mode.
        redirect: Fetch redirect mode.
        referrer: Referrer URL or “no-referrer".
        integrity: Subresource integrity value.
        validate: Whether to validate form before submission.
        append: Use append=True to add child config.
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.config(timeout="5s"))
    <div hx-config="timeout:5s"></div>

    >>> h.div(hx.config(timeout="5s", append=True))
    <div hx-config:append="timeout:5s"></div>

    See Also:
        [view hx-config in htmx documentation](https://four.htmx.org/reference/attributes/hx-config)
    """
    data: dict[str, str | bool] = {}
    if timeout:
        data["timeout"] = timeout
    if credentials:
        data["credentials"] = credentials
    if cache:
        data["cache"] = cache
    if redirect:
        data["redirect"] = redirect
    if referrer:
        data["referrer"] = referrer
    if integrity:
        data["integrity"] = integrity
    if validate is not None:
        data["validate"] = str(validate).lower()
    config_ = " ".join([f"{key}:{value}" for key, value in data.items()])
    return {f"hx-config{':append' if append else ''}{':inherited' if inherited else ''}": config_}


def history_elt(*, inherited: bool = False) -> dict[str, bool]:
    """Marks element to swap on history restore.

    Args:
        inherited: Pass inherited=True to enable inheritance for this attribute.

    Examples:

    >>> h.div(hx.history_elt())
    <div hx-history-elt></div>

    >>> h.div(hx.history_elt(inherited=True))
    <div hx-history-elt:inherited></div>

    See Also:
        [view hx-history-elt in htmx documentation](https://four.htmx.org/reference/attributes/hx-history-elt)
    """
    return {f"hx-history-elt{':inherited' if inherited else ''}": True}
