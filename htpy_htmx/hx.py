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


def morph_skip(*, inherited: bool = False) -> dict[str, bool]:
    """Skip morphing with attributes and children"""
    return {f"hx-morph-skip{':inherited' if inherited else ''}": True}


def morph_skip_children(*, inherited: bool = False) -> dict[str, bool]:
    """Skip morphing with children only; attributes still morph"""
    return {f"hx-morph-skip-children{':inherited' if inherited else ''}": True}


def target(selector: _selector, *, inherited: bool = False) -> dict[str, str]:
    """Controls where response is inserted.

    Args:
        selector: An extended CSS selector.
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

    https://four.htmx.org/reference/attributes/hx-vals
    """
    data_string = json.dumps(data, cls=_HTMXJSONEncoder)
    return {
        f"hx-vals{':append' if append else ''}{':inherited' if inherited else ''}": f"{'js:' if js else ''}{data_string}"
    }


def include(
    selector: _selector, *, append: bool = False, inherited: bool = False
) -> dict[str, str]:
    """Includes additional element values in request.

    https://four.htmx.org/reference/attributes/hx-include
    """
    return {f"hx-include{':append' if append else ''}{':inherited' if inherited else ''}": selector}


def swap_oob(
    swap_style: _swap_style | bool = True, selector: _selector = "", *, inherited: bool = False
) -> dict[str, str]:
    """Marks response elements to swap into page by ID.

    https://four.htmx.org/reference/attributes/hx-swap-oob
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

    https://four.htmx.org/reference/attributes/hx-select-oob
    """
    return {f"hx-select-oob{':inherited' if inherited else ''}": ", ".join(selector)}


def push_url(push: bool = True, *, inherited: bool = False) -> dict[str, str]:
    """Pushes URL into browser history.

    https://four.htmx.org/reference/attributes/hx-push-url
    """
    return {f"hx-push-url{':inherited' if inherited else ''}": str(push).lower()}


def replace_url(replace: bool = True, *, inherited: bool = False) -> dict[str, str]:
    """Replaces current URL in browser history.

    https://four.htmx.org/reference/attributes/hx-replace-url
    """
    return {f"hx-replace-url{':inherited' if inherited else ''}": str(replace).lower()}


def headers(data: dict[str, Any], *, js: bool = False, inherited: bool = False) -> dict[str, str]:
    """Adds custom headers to request.

    https://four.htmx.org/reference/attributes/hx-headers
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

    https://four.htmx.org/reference/attributes/hx-encoding
    """
    return {f"hx-encoding{':inherited' if inherited else ''}": encoding_string}


def indicator(
    selector: _selector, *, append: bool = False, inherited: bool = False
) -> dict[str, str]:
    """Specifies loading indicator element.

    https://four.htmx.org/reference/attributes/hx-indicator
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

    https://four.htmx.org/reference/attributes/hx-sync
    """
    return {f"hx-sync{':inherited' if inherited else ''}": f"{selector}:{strategy}"}


def confirm(confirmation_prompt: str, *, inherited: bool = False) -> dict[str, str]:
    """Shows confirmation dialog before request.

    https://four.htmx.org/reference/attributes/hx-confirm
    """
    return {f"hx-confirm{':inherited' if inherited else ''}": confirmation_prompt}


def validate(validate: bool = True, *, inherited: bool = False) -> dict[str, str]:
    """Validates before submitting request.

    https://four.htmx.org/reference/attributes/hx-validate
    """
    return {f"hx-validate{':inherited' if inherited else ''}": str(validate).lower()}


def disable(*selector: _selector, merge: bool = False, inherited: bool = False) -> dict[str, str]:
    """Disables elements during request.

    https://four.htmx.org/reference/attributes/hx-disable
    """
    return {
        f"hx-disable{':merge' if merge else ''}{':inherited' if inherited else ''}": ", ".join(
            selector
        )
    }


def ignore(*, inherited: bool = False) -> dict[str, bool]:
    """Disables htmx processing for element.

    https://four.htmx.org/reference/attributes/hx-ignore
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

    https://four.htmx.org/reference/attributes/hx-config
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
