from pathlib import Path
p=Path(__file__).resolve().parent/"www/download/brochure.pdf"
p.parent.mkdir(parents=True,exist_ok=True)
# Valid PDF with one blank page and a 10 MB uncompressed padding comment in a stream.
stream=b"q\n"+b"%"+b"x"*9_999_000+b"\nQ\n"
objects=[b"<< /Type /Catalog /Pages 2 0 R >>",b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 200] /Contents 4 0 R >>",b"<< /Length "+str(len(stream)).encode()+b" >>\nstream\n"+stream+b"endstream"]
data=bytearray(b"%PDF-1.4\n");offsets=[]
for i,obj in enumerate(objects,1):
    offsets.append(len(data));data+=f"{i} 0 obj\n".encode()+obj+b"\nendobj\n"
xref=len(data);data+=b"xref\n0 5\n0000000000 65535 f \n"
for o in offsets:data+=f"{o:010d} 00000 n \n".encode()
data+=f"trailer\n<< /Size 5 /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
p.write_bytes(data)
print(p,len(data))
