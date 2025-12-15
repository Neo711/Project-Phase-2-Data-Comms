import socket
import ssl
#this is for the network config
def tls_client():
    serverip = "127.0.0.1"
    serverport = 13000
    sizebuffer = 1024
    #this is to create the context for TLS for verying server
    context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    #context to disable hostname because of self sign certificate,server to present a valid certificate, load server's certificate
    context.check_hostname = False
    context.verify_mode = ssl.CERT_REQUIRED
    context.load_verify_locations("server.crt")

    try:
        #create a TCP socket
        socketraw = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sockettls = context.wrap_socket(socketraw, server_hostname=serverip)
        #to connect to TLS server
        sockettls.connect((serverip, serverport))
        print("TLS connection established.")
        #to get the message from user and encrypt it and send it to server
        message = input("Enter message to send securely: ")
        sockettls.sendall(message.encode())
        #receive echo from server
        data = sockettls.recv(sizebuffer)
        print("Received secure echo:", data.decode())
    #to handle TLS errors
    except ssl.SSLError as e:
        print("TLS error:", e)
    #to handle case where connection failed
    except ConnectionRefusedError:
        print("Connection failed. Is the TLS server running?")
    #to allow user to stop client
    except KeyboardInterrupt:
        print("\nClient stopped by user.")
    #to close TLS socket
    finally:
        sockettls.close()
        print("TLS socket closed.")

if __name__ == "__main__":
    tls_client()
