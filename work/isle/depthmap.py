from pathlib import Path
import cv2,sys,time
import numpy as np
import onnxruntime as ort
opts=ort.SessionOptions()
opts.intra_op_num_threads=4
opts.inter_op_num_threads=1
opts.enable_cpu_mem_arena=False
m=ort.InferenceSession('../dav2q.onnx',opts,providers=['CPUExecutionProvider'])
for i in sys.argv[1:]:
    rgb=cv2.cvtColor(cv2.imread(i+'.png'),cv2.COLOR_BGR2RGB)
    print(i,rgb.shape,flush=True)
    image=cv2.resize(rgb,(966,546),interpolation=cv2.INTER_AREA)
    arr=(image.astype('float32')/255.-[.485,.456,.406])/[.229,.224,.225]
    inp=np.ascontiguousarray(arr.transpose(2,0,1)[None],np.float32)
    dep=m.run(None,{m.get_inputs()[0].name:inp})[0].squeeze()
    a,b=np.percentile(dep,[.2,99.8])
    z=np.clip((dep-a)/(b-a),0.,1.)
    cv2.imwrite(i+'d.png',(65535*z).astype('uint16'))
