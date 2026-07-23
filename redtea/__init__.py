from .tags import Tag

Html = Tag("html")
Head = Tag("head")
Body = Tag("body")
Title = Tag("title")
Meta = Tag("meta", void=True)
Link = Tag("link", void=True)
Style = Tag("style")
Script = Tag("script")

Div = Tag("div")
Span = Tag("span")
P = Tag("p")
A = Tag("a")
Img = Tag("img", void=True)
Br = Tag("br", void=True)
Hr = Tag("hr", void=True)

H1 = Tag("h1")
H2 = Tag("h2")
H3 = Tag("h3")
H4 = Tag("h4")
H5 = Tag("h5")
H6 = Tag("h6")

Ul = Tag("ul")
Ol = Tag("ol")
Li = Tag("li")

Table = Tag("table")
Thead = Tag("thead")
Tbody = Tag("tbody")
Tr = Tag("tr")
Td = Tag("td")
Th = Tag("th")

Form = Tag("form")
Input = Tag("input", void=True)
Button = Tag("button")
Label = Tag("label")
Select = Tag("select")
Option = Tag("option")
Textarea = Tag("textarea")
Fieldset = Tag("fieldset")
Legend = Tag("legend")

Section = Tag("section")
Article = Tag("article")
Header = Tag("header")
Footer = Tag("footer")
Nav = Tag("nav")
Main = Tag("main")
Aside = Tag("aside")

Strong = Tag("strong")
Em = Tag("em")
Small = Tag("small")
Pre = Tag("pre")
Code = Tag("code")
Blockquote = Tag("blockquote")

Figure = Tag("figure")
Figcaption = Tag("figcaption")

Video = Tag("video")
Audio = Tag("audio")
Source = Tag("source", void=True)
Iframe = Tag("iframe")

Svg = Tag("svg")
Path = Tag("path")

__all__ = (
    "Html",
    "Head",
    "Body",
    "Title",
    "Meta",
    "Link",
    "Style",
    "Script",
    "Div",
    "Span",
    "P",
    "A",
    "Img",
    "Br",
    "Hr",
    "H1",
    "H2",
    "H3",
    "H4",
    "H5",
    "H6",
    "Ul",
    "Ol",
    "Li",
    "Table",
    "Thead",
    "Tbody",
    "Tr",
    "Td",
    "Th",
    "Form",
    "Input",
    "Button",
    "Label",
    "Select",
    "Option",
    "Textarea",
    "Fieldset",
    "Legend",
    "Section",
    "Article",
    "Header",
    "Footer",
    "Nav",
    "Main",
    "Aside",
    "Strong",
    "Em",
    "Small",
    "Pre",
    "Code",
    "Blockquote",
    "Figure",
    "Figcaption",
    "Video",
    "Audio",
    "Source",
    "Iframe",
    "Svg",
    "Path",
)
