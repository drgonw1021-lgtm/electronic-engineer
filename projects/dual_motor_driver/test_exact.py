import re, os, uuid
src = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
dst = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver\test_exact.sch"

with open(src, 'rb') as f:
    data = f.read()

new_uuid = str(uuid.uuid4()).upper()
data_str = data.decode('utf-8')
data_str = re.sub(
    r'\(uuid "[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"\)',
    '(uuid "' + new_uuid + '")',
    data_str
)

with open(dst, 'wb') as f:
    f.write(data_str.encode('utf-8'))

with open(dst, 'rb') as f:
    first = f.read(20)
print("First 20 bytes: " + first.hex())
print("Has CRLF: " + str(first[10:12] == b'\r\n'))
print("New UUID: " + new_uuid)
print("Size: " + str(os.path.getsize(dst)) + " bytes")