from PIL import Image
frames=[Image.open(f"canvas{i}.png").convert("RGB") for i in range(8)]
frames[0].save('canvas.png')
frames[0].save('all-12-sets-48px.gif',save_all=True,append_images=(frames*5)[1:],duration=[90,90,80,90,90]*8,loop=0,optimize=False)
print('24 atlas calls x 8 frames',len(set(im.tobytes() for im in frames)))
