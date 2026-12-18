from PIL import Image
im=Image.new('RGB',(960,540),(32,66,75))
for i,k in enumerate(['final0_023.jpg','final1_050.jpg','final2_000.jpg','final3_000.jpg','final4_000.jpg','jade/044.png']):
 x=Image.open(k).resize((320,180));im.paste(x,(i%3*320,i//3*180))
im.save('land3.jpg')

