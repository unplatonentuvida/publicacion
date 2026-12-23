import sys; sys.argv=['x']
exec(open('arco.py').read().split("if __name__")[0])
# portada B (imagen grande) con titular en dos líneas
im = terra_bg(4); ill = Image.new('RGBA', (W*2, H*2), (0,0,0,0)); ILL['dos_arco'](ImageDraw.Draw(ill), 2, ill)
ill = ill.resize((W, H)).crop((0, 300, W, 1300)).resize((int(W*1.25), 1250)); im.alpha_composite(ill, (-(ill.width-W)//2, 520))
d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 600), fill=(12, 17, 42, 255)); kicker(im, 'El cristianismo antes de Cristo'); d = ImageDraw.Draw(im)
d.text((W-90, 296), 'C·36', font=font(88, w='SemiBold'), fill=GOLD, anchor='rm')
rich_line(d, W/2, 436, 'El justo al que', 100, CREAM, center=True); rich_line(d, W/2, 544, 'todos creen *malo*', 100, CREAM, center=True)
im.convert('RGB').save('/tmp/cser/c36/C36_portada.png')
