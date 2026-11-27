import pymupdf
from pprint import pprint
doc=pymupdf.open("rl.pdf")
output=open("output1.txt","wb")
font_sizes=[]
target_sizes = {14.35, 17.22, 24.79, 31.99}
for pages in doc:
    meta_data=pages.get_text("dict")
    for block in meta_data["blocks"]:
        if block["type"]==0:
            for line in block["lines"]:
                for span in line["spans"]:
                    #font_sizes.append(round(span["size"],2))
                    if round(span["size"],2) in target_sizes:
                        print(f"text:{span['text']}")
                        print(f"size:{span['size']}")
                        print(f"size:{span['font']}")
                        print(f"size:{span['flags']}")
                        print("-----------------------------------")
                        
                            
    
                        
        if block["type"]!=0:
            continue
#sizes_count={}
#for sizel in font_sizes:
 #   if sizel in sizes_count:
  #      sizes_count[sizel]+=1
   # else:
    #    sizes_count[sizel]=1
#pprint(sizes_count)


#pprint(font_sizes)
            

output.close()
doc.close()
    