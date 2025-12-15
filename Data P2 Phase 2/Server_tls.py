import socket
import ssl
#this is for the network config
def tls_server():
    serverip = "127.0.0.1"
    serverport = 13000
    sizebuffer = 1024

    #these are the context for TSL and SSL and to load the certificate and private key
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile="server.crt", keyfile="server.key")

     #these are the sockets for TCP, allow server to reuse address, bind to specified IP and port, and listening for connections
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((serverip, serverport))
    server_socket.listen(5)

    print(f"TLS Server listening on {serverip}:{serverport}")

    try:
        #this is for keeping server running
        while True:
            #this is for accepting new client connection
            client_socket, addr = server_socket.accept()
            print(f"Incoming connection from {addr}")

            try:
                #to make sure to wrap the socket with encryption
                contexttls = context.wrap_socket(client_socket, server_side=True)
                print("TLS handshake completed.")
                #to receive encrypted data from client
                data = contexttls.recv(sizebuffer)
                print("Secure message received:", data.decode())
                #echo data back to client and make it secure
                contexttls.sendall(data)
                print("Secure echo sent.")

            #this is to handle TLS errors
            except ssl.SSLError as e:
                print("TLS error:", e)
            finally:
                #to make sure connection gets closed
                contexttls.close()
                print("TLS connection closed.")

    except KeyboardInterrupt:
        print("\nServer stopped by user.")
    finally:
        server_socket.close()
        print("Server socket closed.")

if __name__ == "__main__":
    tls_server()
