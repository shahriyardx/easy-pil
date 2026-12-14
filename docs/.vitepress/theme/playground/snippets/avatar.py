from easy_pil import Canvas, Editor, Font

avatar = Editor("/samples/avatar.png").resize((160, 160)).circle_image()

editor = Editor(Canvas((560, 220), color="#1d2139"))
editor.paste(avatar, (30, 30))
editor.text(
    (220, 70), "Nova Sterling", font=Font.poppins("bold", size=34), color="#f1f2fa"
)
editor.text(
    (220, 120), "Level 42 · 1,024 XP", font=Font.poppins(size=22), color="#8b93ff"
)
editor.rounded_corners(24)
