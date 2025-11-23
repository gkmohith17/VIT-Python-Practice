from scapy.all import*
from collections import Counter
import pandas as pd
import plotly.graph_objects as go

packets = rdpcap('example.pcap') #accessing your file from the folder

counttt=0
s=[]
for pkt in packets:
    if TCP in pkt:
        try:
            s.append(pkt[TCP].dport)
            counttt +=1
        except:
            pass

print(counttt)   #counting the number of TCP packets in the given PCAP file
col_count = Counter(s)     #counter function counts the similar number of elemetns and puts it's in a dictonaryy format
data = {'Port': list(col_count.keys()), 'Count': list(col_count.values())}
df = pd.DataFrame(data)
#table = pd.pivot_table(df, values='Count', index='Port', aggfunc=sum)
#fig = go.Figure(data=go.Heatmap(z=table.values,x=table.columns,y=table.index,colorscale='Viridis'))

#fig.show()
#print(table)
print(data)

fig = go.Figure(data=[go.Sunburst(labels=data['Port'],parents=['']*len(data['Port']),values=data['Count'])])
fig.update_layout(title='Sunburts Chart for TCP Ports Occurence  ')
fig.show(   )