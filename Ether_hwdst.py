"""from scapy.all import*
from collections import Counter
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go

packets = rdpcap('trial.pcap') #access the file from folder

s=[]
for pkt in packets:
    if Ether in pkt:
        try:
            s.append(pkt[Ether].hwdst)
        except:
            pass

col_count = Counter(s)
print(col_count)

counts = list(col_count.keys())
headings = list(col_count.values())

fig = go.Figure(data=[go.Bar(y=headings, x=counts,marker=dict(color='red'))])
fig.add_trace(go.Scatter(x=headings, y=counts, mode='lines', fill='tozeroy', line=dict(color='blue'), name='ARP Source Count'))

fig.update_layout(title='ARP Source and its count')

fig.show()"""
import plotly.graph_objs as go
from collections import Counter
from scapy.all import *

def plot_ip_src(packets):
    srcIP = []

    # Extract source IP addresses from packets
    for pkt in packets:
        if IP in pkt:
            try:
                srcIP.append(pkt[IP].src)
            except:
                pass

    # Count the occurrences of each source IP
    cnt = Counter(srcIP)

    # Separate keys and values for plotting
    xData = list(cnt.keys())
    yData = list(cnt.values())

    # Create a bar graph
    fig = go.Figure(data=[go.Bar(x=xData, y=yData, marker=dict(color=yData, colorscale='Viridis'))])
    fig.update_layout(title='IP Source Occurrence', xaxis_title='IP Source Address', yaxis_title='Count',
    paper_bgcolor='lightgray', plot_bgcolor='lavenderblush')

    # Add text in the side areas
    fig.update_layout(annotations=[
        dict(
            text='Text on the left side',
            x=1,  # X-coordinate
            y=1.07,  # Y-coordinate
            xref='paper',  # Reference is the paper (entire plot)
            yref='paper',
            showarrow=False,
            font=dict(size=25,color='red')  # Do not show an arrow
        ),
    ])

    fig.show()


packets = rdpcap('final.pcap')
plot_ip_src(packets)
