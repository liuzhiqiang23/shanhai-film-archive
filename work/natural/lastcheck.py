exec(open('verify_edit.py').read().split("if 'lite' in sys.argv:")[0])
for f in ['small','revised']:
    timestamps(f,3600)
    c=cap(f)
    c.set(1,1675)
    prev=None
    for idx in range(1675,1729):
        a=cv2.resize(read(c),(320,180))
        if idx in [1679,1680,1681,1682,1683,1719,1720,1721,1722,1723]:
            print(f,idx,round(cv2.absdiff(a,prev).mean(),2))
        prev=a
    c.release()

