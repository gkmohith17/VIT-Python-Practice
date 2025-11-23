from scapy.all import *
from collections import Counter
import plotly.graph_objects as go
import time 

packets = rdpcap('trial.pcap')

s = []
for pkt in packets:
    if Ether in pkt:
        try:
            s.append(pkt[Ether].type)
        except:
            pass

col_count = Counter(s)
xData = list(col_count.keys())
yData = list(col_count.values())

fig = go.Figure(data=[go.Pie(labels=xData, values=yData, hole=0.5)])
fig.update_layout(title_text='Ether Type to Count', title_x=0.5)
timestamp = time.strftime("%Y%m%d%H%M%S", time.localtime())
filename = f"D:\VIT 2022-26\PDF Study material\\3rd Sem\CN\CN DA\ipttl\ether_type_counts_{timestamp}.png"
fig.write_image(filename, format="png")
fig.show()




"""cnt=Counter()

for ip in s:
    cnt[ip] +=1

xData=[]
yData=[]
for ip, count in cnt.most_common():
    xData.append(ip)
    yData.append(count) 

plotly.offline.plot({
"data":[  plotly.graph_objs.Bar( x=xData, y=yData) ]
})
    
plotly.offline.plot({
   "data":[plotly.graph_objs.Bar(x=xData, y=yData)],
"layout":plotly.graph_objs.Layout(title="Source IP Occurrence",
xaxis=dict(title="Src IP"),
       yaxis=dict(title="Count"))})"""