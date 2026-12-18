from PIL import Image
im=Image.new('RGB',(960,540),(32,66,75))
for i,k in enumerate(['clean0_023.jpg','clean1_050.jpg','clean2_000.jpg','clean3_000.jpg','clean4_000.jpg','jade/044.png']):
 x=Image.open(k).resize((320,180));im.paste(x,(i%3*320,i//3*180))
im.save('land2.jpg')

