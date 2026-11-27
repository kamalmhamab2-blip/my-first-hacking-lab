import socket

print("=== فاحص المنافذ - جهازي انا بس ===")
target = "127.0.0.1"
ports = [21, 22, 23, 80, 443, 3306, 8080, 8000, 8888]

print(f"بفحص: {target} ...")

for port in ports:
    s = socket.socket()
    s.settimeout(0.5)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"[+] المنفذ {port} مفتوح OPEN")
    else:
        print(f"[-] المنفذ {port} مقفول")
    s.close()

print("خلصنا الفحص!")

