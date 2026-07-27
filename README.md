# Red Tea

Quick HTML generation library

## Usage

```python
import redtea as rt

output = rt.Div(
    {
        'id': "heidi",
        'class': ["primary parent"]
    },
    {'data-on:click': "@get('updates')"},
    "Hello ",
    rt.Span(
        "Red T", 34, " !"
    )
)

# <div id="heidi" class="primary parent">Hello <span>Red T34 !</span></div>
```

## Comments

Basically a stario x htpy lovechild.

HTML generation is synchronous.

I'd like to have htpy shorthands ("#id .class .class")
in the future. Not sure where to put that:
in an item, an argument...?

Yes, attrs overwrite.

Python >= 3.10 
because I like the match syntax.

Making a custom tag is easy:

```python
import redtea as rt

MyTag = rt.Tag("my-tag", void=True)

print(MyTag())

# <my-tag/>
```

Thinking about it, it's not really what I wanted:
why can't i write pieces of html in a folder and compose that.
