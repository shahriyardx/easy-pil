from easy_pil import Canvas, Editor, Font, LinearGradient

editor = Editor(
    Canvas(
        (640, 320), color=LinearGradient(["#323a63", "#20243d"], direction="diagonal")
    )
)
editor.ellipse((470, -60), 260, 260, fill="#585f81")
editor.text(
    (48, 96), "Hello, easy-pil", font=Font.montserrat("bold", size=46), color="#f1f2fa"
)
editor.text(
    (50, 166),
    "Image editing with Pillow",
    font=Font.montserrat(size=24),
    color="#c9cbda",
)
editor.rounded_corners(28)
