from scapy.all import*
from collections import Counter
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go
import plotly

packets = rdpcap('trial.pcap') #access the file from folder

s=[]
for pkt in packets:
    if Ether in pkt:
        try:
            s.append(pkt[Ether].hwsrc)
        except:
            pass

"""col_count = Counter(s)
print(col_count)

counts = list(col_count.keys())
headings = list(col_count.values())

layout = go.Layout(title='Sunburst Chart for Two Attributes')
fig = go.Figure(go.Sunburst(labels=headings, parents=headings, values=counts))
fig.update_layout(layout)
fig.show()

fig = go.Figure(data=[go.Pie(labels=headings, values=counts)])  #here the chart is being printed using plotgraph 


# showing the plot
fig.show() """

cnt=Counter()

for ip in s:
    cnt[ip] += 1

xData=[]
yData=[]
for ip, count in cnt.most_common():
    xData.append(ip)
    yData.append(count) 

"""plotly.offline.plot({
"data":[  plotly.graph_objs.Bar( x=xData, y=yData) ]
})"""

plotly.offline.plot({"data":[go.Bar(x=xData, y=yData)],"layout":go.Layout(title="Source IP Occurrence",
xaxis=dict(title="Ether HwSrc"),yaxis=dict(title="Number"))})
