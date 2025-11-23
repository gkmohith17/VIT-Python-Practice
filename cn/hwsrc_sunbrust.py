from scapy.all import*
from collections import Counter
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go

packets = rdpcap('trial.pcap') #access the file from folder

s=[]
for pkt in packets:
    if Ether in pkt:
        try:
            s.append(pkt[Ether].hwsrc)
        except:
            pass

col_count = Counter(s)
print(col_count)

headings = list(col_count.keys())
counts = list(col_count.values())

fig = go.Figure(go.Sunburst(labels=headings,parents=['']*len(headings),values=counts))
fig.update_layout(title='Sunburst Chart for Sender Hardware Occurrence')

fig.show()
