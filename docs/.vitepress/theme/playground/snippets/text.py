from easy_pil import Canvas, Editor, Font, LinearGradient

editor = Editor(Canvas((640, 220), color="#171a2e"))
editor.gradient_text(
    (40, 50),
    "easy-pil",
    Font.montserrat("bold", size=96),
    LinearGradient(["#c4c8ff", "#8b93ff", "#5eead4"]),
)
