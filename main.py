import redtea as rt

xtag = rt.Tag("X", void=True)

output = rt.Div(
    {'id': "heidi"},
    {'class': ["primary parent"]},
    "Hello ",
    xtag(),
    rt.Span(
        "Red T", 34, " !"
    )
)

print(output)
