"""ClientTracker Engine"""
import json,time

class ClientTracker:
    def __init__(self):
        self.clients={}
    
    def track(self,mac,signal_dbm,ssid=None,timestamp=None):
        if timestamp is None: timestamp=time.time()
        if mac not in self.clients:
            self.clients[mac]={"first_seen":timestamp,"last_seen":timestamp,"signals":[],"ssids":set()}
        self.clients[mac]["last_seen"]=timestamp
        self.clients[mac]["signals"].append(signal_dbm)
        if ssid: self.clients[mac]["ssids"].add(ssid)
    
    def get_client(self,mac):
        c=self.clients.get(mac)
        if c:
            return {"mac":mac,"first_seen":c["first_seen"],"last_seen":c["last_seen"],
                    "avg_signal":round(sum(c["signals"])/len(c["signals"]),1),
                    "ssids":list(c["ssids"]),"probes":len(c["signals"])}
        return None
    
    def get_summary(self):
        return {"total_clients":len(self.clients),
                "active":[mac for mac,c in self.clients.items() if time.time()-c["last_seen"]<300]}
