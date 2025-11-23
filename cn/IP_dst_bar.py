from scapy.all import*
from collections import Counter
import plotly

packets = rdpcap('trial.pcap')    #choose ur file

srcIP=[]
for pkt in packets:
    if IP in pkt:
        try:
            srcIP.append(pkt[IP].proto)   
        except:
            pass

cnt=Counter()

for ip in srcIP:
    cnt[ip] += 1

xData=[]
yData=[]
for ip, count in cnt.most_common():
    xData.append(ip)
    yData.append(count) 

"""plotly.offline.plot({
"data":[  plotly.graph_objs.Bar( x=xData, y=yData) ]
})"""

plotly.offline.plot({
   "data":[plotly.graph_objs.Bar(x=xData, y=yData)],
"layout":plotly.graph_objs.Layout(title="Destination IP Occurrence",
xaxis=dict(title="Dst IP"),
       yaxis=dict(title="Number"))})