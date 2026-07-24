from html import escape
from dataclasses import dataclass


def _escape(value):
    # ... why would you escape quotes?
    return escape(str(value), quote=False)


def _attrs_to_str(attrs):
    # could use a match case rewrite
    parts = []
    for key, value in attrs.items():
        if value is False or value is None:
            continue

        if value is True:
            parts.append(f" {_escape(key)}")
            continue

        if isinstance(value, dict):
            value = ";".join(f"{k}:{v}" for k, v in value.items())

        elif isinstance(value, (list, tuple)):
            value = " ".join(str(v) for v in value)

        parts.append(f' {_escape(key)}="{_escape(value)}"')

    return "".join(parts)


def _render_children(children):
    # child and children... it gets a bit weird here
    match children:
        case None | bool():
            # to do patterns like: Div() and is_user
            return ""

        case RawHTML():
            return children.value

        case str() | int() | float():
            return _escape(children)

        case list() | tuple():
            return "".join(_render_children(child) for child in children)

        case _ if callable(children):
            return _render_children(children())

        case _:
            raise TypeError(f"{children!r} is not a valid child")


@dataclass(frozen=True, slots=True)
class Tag:
    name: str
    void: bool = False # self-closing elements are called "void"

    def __call__(self, *args):
        attrs = {}
        children = []

        for arg in args:
            if isinstance(arg, dict):
                attrs.update(arg)
            else:
                children.append(arg)

        return self.render(attrs, children)

    def render(self, attrs, children):
        opening = (
            f"<{self.name}"
            f"{_attrs_to_str(attrs)}"
            f"{'/>' if self.void else '>'}"
        )

        if self.void:
            return opening

        # RawHTML will prevent it from being escaped again
        return RawHTML(
            opening +
            _render_children(children) +
            f"</{self.name}>"
        )


@dataclass(frozen=True, slots=True)
class RawHTML:
    value: str

    def __str__(self):
        return self.value


def Comment(text):
    return RawHTML(f"<!--{str(text).replace('--', '')}-->")
