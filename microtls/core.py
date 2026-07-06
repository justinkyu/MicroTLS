import socket
import ssl


def inspect(host, port=443):

    print()
    print("MicroTLS")
    print("=" * 40)

    try:

        context = ssl.create_default_context()

        with socket.create_connection((host, port), timeout=10) as sock:
            with context.wrap_socket(sock, server_hostname=host) as tls:

                cert = tls.getpeercert()

                print("Host:", host)
                print("Port:", port)
                print("TLS Version:", tls.version())
                print("Cipher:", tls.cipher()[0])

                print()

                print("Certificate")

                subject = dict(x[0] for x in cert["subject"])
                issuer = dict(x[0] for x in cert["issuer"])

                print("Common Name :", subject.get("commonName", "Unknown"))
                print("Issuer      :", issuer.get("commonName", "Unknown"))
                print("Expires     :", cert.get("notAfter", "Unknown"))

    except Exception as e:

        print("TLS inspection failed.")
        print(e)
