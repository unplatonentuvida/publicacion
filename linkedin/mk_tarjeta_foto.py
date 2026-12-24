from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, sys, colorsys
F='/tmp/fnt/package/files/'
W,H=1200,627; BAND=36
GOLD=(0xE0,0xB4,0x5A); CREAM=(0xF2,0xE9,0xD8); TERRA=(0xC8,0x79,0x4A); WHITE=(255,255,255)
def bgmask(src, kind):
    a=np.asarray(src).astype(np.float32)/255
    hsv=np.asarray(src.convert('HSV')).astype(np.float32)
    h,s,v=hsv[...,0]*360/255,hsv[...,1]/255,hsv[...,2]/255
    if kind=='auriga':   # beige/orange wall
        m=((h>18)&(h<50)&(s>0.30)&(v>0.45)).astype(np.float32)
    else:                # grey/white backdrop and plexi
        m=((s<0.16)&(v>0.33)).astype(np.float32)
    mi=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(6))
    return np.asarray(mi).astype(np.float32)/255
def card(srcfile,crop,kind,cx,cy,lines,sub,credit,out,shift=40):
    src=Image.open(srcfile).convert('RGB').crop(crop)
    ph_h=H-BAND; ph_w=int(src.width*ph_h/src.height)
    ph=src.resize((ph_w,ph_h),Image.LANCZOS)
    a=np.asarray(ph).astype(np.float32)
    m=bgmask(ph,kind)
    yy,xx=np.mgrid[0:ph_h,0:ph_w]
    r=np.sqrt(((xx-ph_w*cx)/(ph_w*0.55))**2+((yy-ph_h*cy)/(ph_h*0.62))**2)
    vig=np.clip(1.25-r*0.95,0,1)**1.5
    k=(0.10+(1.15 if kind=='anti' else 0.95)*vig)*(1-0.95*m)
    a=a*np.clip(k,0,1.05)[...,None]
    ph=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    im=Image.new('RGB',(W,H),(0,0,0)); x0=W-ph_w+shift; im.paste(ph,(x0,0))
    g=np.asarray(im).astype(np.float32)
    fade=np.clip((np.arange(W)-x0)/260,0,1)**1.2
    im=Image.fromarray((g*fade[None,:,None]).astype(np.uint8)); d=ImageDraw.Draw(im)
    f_lab=ImageFont.truetype(F+'eb-garamond-latin-500-normal.woff',25)
    f_big=ImageFont.truetype(F+'eb-garamond-latin-400-normal.woff',54)
    f_it=ImageFont.truetype(F+'eb-garamond-latin-400-italic.woff',25)
    f_cr=ImageFont.truetype(F+'eb-garamond-latin-400-normal.woff',14)
    x,y=64,92; a1='PLATÓN FILÓSOFO, '; b1='PLATÓN CONSULTOR'
    d.text((x,y),a1,font=f_lab,fill=WHITE); d.text((x+d.textlength(a1,font=f_lab),y),b1,font=f_lab,fill=GOLD)
    d.rectangle([x,y+40,x+64,y+43],fill=GOLD)
    yy=y+104
    for l in lines: d.text((x,yy),l,font=f_big,fill=CREAM); yy+=66
    d.text((x,yy+16),sub,font=f_it,fill=GOLD)
    d.text((W-16-d.textlength(credit,font=f_cr),H-BAND-22),credit,font=f_cr,fill=(150,150,150))
    d.rectangle([0,H-BAND,W,H],fill=TERRA)
    im.save(out)
card('auriga.jpg',(150,0,1226,806),'auriga',0.52,0.42,['Quien mejor conoce','una cosa es quien la usa.'],
     'El Citroën 2CV y la República de Platón','Foto: Gunnar Bach Pedersen · dominio público · Auriga de Delfos',
     '/mnt/project-files/linkedin/2027-01-12_2cv_auriga.png',shift=80)
card('anti.jpg',(237,0,1139,806),'anti',0.55,0.45,['Las reglas envejecen.','El propósito, no.'],
     'El testamento de Robert Bosch y el Banquete de Platón','Foto: Marsyas · CC BY 2.5 · Mecanismo de Anticitera, Atenas',
     '/mnt/project-files/linkedin/2027-01-19_bosch_anticitera.png')
