from PIL import Image
im=Image.new('RGB',(960,136*4),(32,66,75))
for i in range(12):
 x=Image.open('Imperial/%03d.png'%(i*12)).resize((320,136));im.paste(x,(i%3*320,i//3*136),x)
im.save('ships.jpg')
