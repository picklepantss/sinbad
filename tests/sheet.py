import sys
from PIL import Image
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ims=[Image.open(f).convert('RGB') for f in sys.argv[4:]]
ims=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in ims]; h=max(i.height for i in ims); rows=-(-len(ims)//cols); S=Image.new('RGB',(cols*w,rows*h),(20,20,30))
for k,i in enumerate(ims): S.paste(i,(k%cols*w,k//cols*h))
S.save(out,quality=88)
