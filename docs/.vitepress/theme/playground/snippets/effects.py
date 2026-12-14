from easy_pil import Duotone, Editor, Vignette

editor = Editor("/samples/photo.png")
editor.effect(Duotone(dark_color="#20243d", light_color="#f1f2fa"))
editor.effect(Vignette())
