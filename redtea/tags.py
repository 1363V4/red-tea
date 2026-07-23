from html import escape
from dataclasses import dataclass


def _escape(value):
    return escape(str(value), quote=True)


def _attrs_to_str(attrs):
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
    print("children are", children)
    # child and children... it gets a bit weird here
    match children:
        case None | bool():
            # to do Div() and is_user
            return ""

        case RawHTML():
            return children.value

        case str() | int() | float():
            print("valooooo")
            return _escape(children)

        case list() | tuple():
            print("list!")
            return "".join(_render_children(child) for child in children)

        case _ if callable(children):
            print("callabe!")
            return _render_children(children())

        case _:
            raise TypeError(f"{children!r} is not a valid child")


@dataclass(frozen=True, slots=True)
class Tag:
    name: str
    void: bool = False # self-closing elements are called "void"

    def __call__(self, *args):
        print(f"I am called {self.name}")
        attrs = {}
        children = []

        for arg in args:
            print(f"Current arg: {arg}")
            if isinstance(arg, dict):
                attrs.update(arg)
            else:
                children.append(arg)

            print(f"{self.name} was formed with {attrs} and {children}")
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
    return RawHTML(f"<!--{str(text).replace('--', '- -')}-->")
