import bpy, numpy as np, os
s=bpy.context.scene
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.color_depth='16'
N=64
im=bpy.data.images.new('cube',width=N*N,height=N,float_buffer=True)
b,g,r=np.mgrid[:N,:N,:N].astype('f')/(N-1)
pixels=np.stack([r**3*8,g**3*8,b**3*8,np.ones_like(r)],axis=-1)
im.pixels.foreach_set(pixels.ravel())
im.save_render(os.path.abspath('cube.png'),scene=s)
