"""from scapy.all import*
from collections import Counter
import plotly

packets = rdpcap('example.pcap')

srcIP=[]
for pkt in packets:
    if IP in pkt:
        try:
               srcIP.append(pkt[IP].src)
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

plotly.offline.plot({
"data":[  plotly.graph_objs.Bar( x=xData, y=yData) ]
})

import plotly.graph_objs as go
from plotly.subplots import make_subplots

# Create a figure with 4 traces
fig = go.Figure()
fig.add_trace(go.Scatter(x=[1, 2, 3], y=[4, 5, 6], name='Trace 1'))
fig.add_trace(go.Scatter(x=[1, 2, 3], y=[10, 11, 12], name='Trace 2'))
fig.add_trace(go.Scatter(x=[1, 2, 3], y=[22, 23, 24], name='Trace 3'))
fig.add_trace(go.Scatter(x=[1, 2, 3], y=[31, 32, 33], name='Trace 4'))

# Create subplots with 2 rows and 2 columns
fig = make_subplots(rows=2, cols=2)

# Add each trace to a subplot
fig.add_trace(fig.data[0], row=1, col=1)
fig.add_trace(fig.data[1], row=1, col=2)
fig.add_trace(fig.data[2], row=2, col=1)
fig.add_trace(fig.data[3], row=2, col=2)

# Update layout
fig.update_layout(title='Multiple Subplots Example', height=600, width=800)

# Show the plot
fig.show()"""

import plotly.graph_objects as go

# Create a basic figure
fig = go.Figure()

# Add a scatter plot (for example)
fig.add_trace(go.Scatter(x=[1, 2, 3, 4, 5], y=[10, 11, 12, 13, 14], mode='lines+markers', name='Example'))

# Add an annotation/comment
fig.add_annotation(
    text="This is a comment.",
    x=3,  # X-coordinate where the comment should be placed
    y=12,  # Y-coordinate where the comment should be placed
    showarrow=True,  # Show an arrow pointing to the annotation
)

# You can further customize the appearance of the annotation
# For example, you can set the arrow properties, text properties, and more.

# Show the graph
fig.show()



