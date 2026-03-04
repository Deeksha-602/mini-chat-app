import socket
from common.config import HOST, PORT, BUFFER_SIZE, ENCODING
from common.logger_config import setup_logger

logger = setup_logger("client", "client.log")

def start_client():
    client_socket = None
    
    try:
        # create socket object
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # connect to server and port
        client_socket.connect((HOST, PORT))
        logger.info("Connected to server at at {HOST}:{PORT}")
        
        while True:
            #take input from user
            message = input("Enter a meassage (type 'exit' to quit): ")
            
            if message.lower() == "exit":
               logger.info("Client existing....")
               break
            
            #Encode and send meassge to server
            client_socket.send(message.encode(ENCODING))
            logger.info(f"Message sent to server: {message}")
            
            # Recieve echo from server
            data = client_socket.recv(BUFFER_SIZE)
            
            if not data:
                logger.info("Server disconnected.")
                break
            
            response = data.decode(ENCODING)
            logger.info(f"Echo from server: {response}")
            
    except Exception as e:
      logger.error(f"Client error: {e}")
    
    finally:
    # Close client socket safely
       if client_socket:
        
        client_socket.close()
        logger.info("Client socket closed..")
    
if __name__ == "__main__":
    start_client()   
   
   
   