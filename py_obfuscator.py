import base64 ,sys

def templete(encoding):
	temp=f'''
code=f\"\"\"
import base64 ,subprocess ; payload={encoding} ; decoded=base64.b64decode(payload).decode("utf-8"); exec(decoded)
\"\"\"
exec(code)
'''
	return temp


def encoding(payload):
	encoded_payload=base64.b64encode(payload.encode("utf-8"))
	return encoded_payload

try:
	payload_file=sys.argv[1]
	output_file=sys.argv[2]
	times=int(sys.argv[3]) or 0
	if (40<times):
		print("make sure ur obfuscate be less than 35")
		exit()
	with open(payload_file,"r") as f:
		payload=f.read()
		
	x=0
	while (x!=times):
		payload = encoding(payload)
		payload=templete(payload)
		x=x+1
		print(f"[+] done of layer {x} of obfuscation")

	with open(output_file,"w") as f:
		f.write(payload)
	print(f"[+] obfuscation is done your file saved as {output_file}")

except:
	print("python auto_obf.py <input file> <output file> <times>")