from easy_pil import Canvas, Editor, Font, GifEditor

frames = [
    Editor(Canvas((260, 120), color=c)).image for c in ("#323a63", "#585f81", "#8b93ff")
]
frames[0].save(
    "/tmp/in.gif", save_all=True, append_images=frames[1:], duration=300, loop=0
)

gif = GifEditor("/tmp/in.gif")
gif.text((24, 36), "easy-pil", font=Font.poppins("bold", size=36), color="white")
gif.show()
