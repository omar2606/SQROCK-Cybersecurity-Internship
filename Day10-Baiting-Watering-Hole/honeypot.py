from http.server import HTTPServer, BaseHTTPRequestHandler
import datetime
import json

LOG = []

def save_log():
    with open("honeypot_log.json", "w") as f:
        json.dump(LOG, f, indent=4)

#class
class honeyhandler(BaseHTTPRequestHandler):
    def do_GET(self):

        entry = {
             "Time" : str(datetime.datetime.now()) , #records time that visit happend
             "IP" : self.client_address[0] ,         #record ip address   
             "path" : self.path ,                    #record what did the vistor requested exactly
             "agent": self.headers.get("User-Agent", "?")      
        }

        #store captured log
        LOG.append(entry)
        save_log()

        #Display the data captured
        print(json.dumps(entry,indent=4))

        #Send a normal HTTP response
        self.send_response(200)
        self.end_headers()

        #Return a harmless message to the visitor
        self.wfile.write(b"Thanks for visiting!")




if __name__ == "__main__":
    print("Honeypot running on http://127.0.0.1:8080")
    HTTPServer(("127.0.0.1", 8080), honeyhandler).serve_forever()

