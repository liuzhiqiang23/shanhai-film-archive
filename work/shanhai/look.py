from PIL import Image
im=Image.new('RGB',(960,540),(32,66,75))
for i,k in enumerate(['view0_023.jpg','view1_050.jpg','view2_000.jpg','view3_000.jpg','view4_000.jpg','jade/044.png']):
 x=Image.open(k).resize((320,180));im.paste(x,(i%3*320,i//3*180))
im.save('land.jpg')
