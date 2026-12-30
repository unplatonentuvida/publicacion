import sys; sys.argv=['x']
exec(open('/tmp/cser/arco.py').read().split("if __name__")[0])
im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((110, 860, 970, 1170), radius=14, fill=(120, 66, 40, 90), outline=INK+(255,), width=3)
d.text((540, 970), 'Comenta JUSTINO', font=font(84, w='SemiBold'), fill=INK, anchor='ms')
d.text((540, 1048), 'y te mando por privado', font=font(50, True), fill=INK, anchor='ms')
d.text((540, 1113), 'la segunda parte', font=font(50, True), fill=INK, anchor='ms')
im.save('/tmp/cser/c39/rotulo.png')
