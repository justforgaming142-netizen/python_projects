from pypdf import PdfReader, PdfWriter
from pathlib import Path

for item in Path().iterdir():
    if item.suffix == '.pdf':
        print(item)
# mental modal
#get the file name from the user
#look for the file name and load it
fname = input("file name pls: ")
reader = PdfReader('exp.pdf')
pwrite = PdfWriter()
tpgs = len(reader.pages)
wn = tpgs//8
for i in range(0, wn):
    pwrite.add_page(reader.pages[7+8*i])
    pwrite.add_page(reader.pages[0+8*i])
    pwrite.add_page(reader.pages[3+8*i].rotate(180))
    pwrite.add_page(reader.pages[4+8*i].rotate(180))
    pwrite.add_page(reader.pages[1+8*i])
    pwrite.add_page(reader.pages[2+8*i])
    pwrite.add_page(reader.pages[5+8*i].rotate(180))
    pwrite.add_page(reader.pages[6+8*i].rotate(180))
for i in range(wn*8, tpgs):
    pwrite.add_page(reader.pages[i])
pwrite.write(f'{fname}_enfoiled.pdf')
