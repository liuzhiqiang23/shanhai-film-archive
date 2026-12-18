import sys
sys.path.insert(0,'mp')
import mediapipe as mp
import numpy as np
from PIL import Image
vision=mp.tasks.vision
opts=vision.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_path='face_landmarker.task'),num_faces=1,min_face_detection_confidence=.31,min_face_presence_confidence=.31)
with vision.FaceLandmarker.create_from_options(opts) as proc:
    for k,name in enumerate(['hero','child','woman','elder']):
        photo=Image.open('face.png' if k==0 else 'people.png').convert('RGB')
        W,H=photo.size;left=max(0,k-1)*H
        im=photo.crop((left,0,left+H,H))
        res=proc.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(im)))
        data=np.array([[p.x,p.y,p.z] for p in res.face_landmarks[0]])
        data[:,0]=(data[:,0]*H+left)/W
        print(name,len(data),(data[[33,133,263,362,13,14,1,152,10],:2]*[W,H]).round(1))
        np.save(name+'pts.npy',data)

