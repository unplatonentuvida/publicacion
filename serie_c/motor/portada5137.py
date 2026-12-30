import sys, json; D = '/tmp/cser/' + sys.argv[1]; sys.argv = ['x']
exec(open('arco.py').read().split("if __name__")[0])
c = json.load(open(D + '/portada.json'))
im = terra_bg(4); ill = Image.new('RGBA', (W*2, H*2), (0,0,0,0)); ILL[c['arco']](ImageDraw.Draw(ill), 2, ill)
ill = ill.resize((W, H)).crop((0, 300, W, 1300)).resize((int(W*1.25), 1250)); im.alpha_composite(ill, (-(ill.width-W)//2, 520))
d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 600), fill=(12, 17, 42, 255)); kicker(im, c['book']); d = ImageDraw.Draw(im)
d.text((W-90, 296), c['code'], font=font(88, w='SemiBold'), fill=GOLD, anchor='rm')
for l, y in zip(c['lines'], (436, 552)): rich_line(d, W/2, y, l, 108, CREAM, center=True)
im.convert('RGB').save(D + '/portada.png')
