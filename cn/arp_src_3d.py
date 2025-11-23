from scapy.all import*
from collections import Counter
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go

packets = rdpcap('project3.pcap') #access the file from folder

s=[]
for pkt in packets:
    if ARP in pkt:
        try:
            s.append(pkt[ARP].psrc)
        except:
            pass

col_count = Counter(s)
print(col_count)

counts = list(col_count.keys())
headings = list(col_count.values())

fig = go.Figure(data=go.Scatter3d(x=headings, y=counts, z=counts, mode='lines+markers', marker=dict(size=10)))

# Set axis labels
fig.update_layout(scene=dict(xaxis_title='Count', yaxis_title='Heading', zaxis_title='Heading'))

# Set plot title
fig.update_layout(title='ARP Source and its count')
timestamp = time.strftime("%Y%m%d%H%M%S", time.localtime())
filename = f"D:\VIT 2022-26\PDF Study material\\3rd Sem\CN\CN DA\ether_type_counts_{timestamp}.png"
fig.write_image(filename, format="png")
# Show the plot
fig.show()