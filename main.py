import redtea as rt

xtag = rt.Tag("X", void=True)

output = rt.Div(
    {
        'id': "heidi",
        'class': ["primary parent"]
    },
    {'data-on:click__debounce.1s': "@get('/updates')"},
    "Hello ",
    rt.Span(
        "Red T", 34, " !"
    )
)
print(output)
