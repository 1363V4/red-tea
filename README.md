# Red Tea

Quick HTML generation library

## Usage

```python
import redtea as rt

output = rt.Div(
    {'id': "heidi"},
    {'class': ["primary parent"]},
    "Hello ",
    rt.Span(
        "Red T", 34, " !"
    )
)

# <div id="heidi" class="primary parent">Hello <span>Red T34 !</span></div>
```

## Comments

no async, leave that to the web framework

maybe htpy shorthands ("#id .class .class")

yes attrs overwrite

python 3.? (match syntax)
