# # from scapy.all import *
# # from collections import Counter
# # import plotly.express as px

# # # Load packet data
# # packets = rdpcap('run.pcap')

# # # Extract source IP addresses
# # srcIP = [pkt[IP].src for pkt in packets if IP in pkt]

# # # Count occurrences of each source IP address
# # cnt = Counter(srcIP)
# # xData = list(cnt.keys())
# # yData = list(cnt.values())

# # # Calculate jitter
# # arrival_times = [pkt.time for pkt in packets if IP in pkt]
# # jitter = [arrival_times[i + 1] - arrival_times[i] for i in range(len(arrival_times) - 1)]

# # # Calculate throughput
# # total_bytes = sum(pkt[IP].len for pkt in packets if IP in pkt)
# # total_time = arrival_times[-1] - arrival_times[0]
# # throughput = total_bytes / total_time

# # # Calculate latency
# # sent_packets = [pkt for pkt in packets if IP in pkt and pkt.haslayer(ICMP) and pkt[ICMP].type == 8]
# # received_packets = [pkt for pkt in packets if IP in pkt and pkt.haslayer(ICMP) and pkt[ICMP].type == 0]
# # latency = [received_pkt.time - sent_pkt.time for sent_pkt, received_pkt in zip(sent_packets, received_packets)]

# # # Display jitter, throughput, and latency
# # # print(f"Jitter: {jitter}")
# # print(f"Throughput: {throughput} bytes/second")
# # print(f"Latency: {latency}")

# # # Use px.scatter for a scatter chart
# # fig = px.scatter(x=xData, y=yData, labels={'x': 'Source IP Address', 'y': 'Count'},
# #                  title='Source IP Address Distribution')

# # # Update layout (optional)
# # fig.update_layout(xaxis_title='Source IP Address', yaxis_title='Count')

# # # Show plot
# # fig.show()

# from scapy.all import *
# from collections import Counter
# import plotly.express as px

# # Load packet data
# packets = rdpcap('run.pcap')

# # Extract source IP addresses
# srcIP = [pkt[IP].src for pkt in packets if IP in pkt]

# # Count occurrences of each source IP address
# cnt = Counter(srcIP)
# xData = list(cnt.keys())
# yData = list(cnt.values())

# # Calculate jitter
# arrival_times = [pkt.time for pkt in packets if IP in pkt]
# jitter = [arrival_times[i + 1] - arrival_times[i] for i in range(len(arrival_times) - 1)]

# # Calculate throughput
# total_bytes = sum(pkt[IP].len for pkt in packets if IP in pkt)
# total_time = arrival_times[-1] - arrival_times[0]
# throughput = total_bytes / total_time

# # Calculate latency
# ping_requests = {pkt[ICMP].id: pkt.time for pkt in packets if IP in pkt and pkt.haslayer(ICMP) and pkt[ICMP].type == 8}
# latency = []

# for pkt in packets:
#     if IP in pkt and pkt.haslayer(ICMP) and pkt[ICMP].type == 0:
#         response_time = pkt.time
#         identifier = pkt[ICMP].id
#         if identifier in ping_requests:
#             latency.append(response_time - ping_requests[identifier])

# # Display jitter, throughput, and latency
# # print(f"Jitter: {jitter}")
# print(f"Throughput: {throughput} bytes/second")
# print(f"Latency: {latency}")

# # Use px.scatter for a scatter chart
# fig = px.scatter(x=xData, y=yData, labels={'x': 'Source IP Address', 'y': 'Count'},
#                  title='Source IP Address Distribution')

# # Update layout (optional)
# fig.update_layout(xaxis_title='Source IP Address', yaxis_title='Count')

# # Show plot
# fig.show()

from scapy.all import *
from collections import Counter
import plotly.express as px
from plotly.subplots import make_subplots

# Load packet data
packets = rdpcap('digital.pcap')

# Extract IP destinations
ip_destinations = [pkt[IP].dst for pkt in packets if IP in pkt]

# Count occurrences of each IP destination
cnt = Counter(ip_destinations)
xData = list(cnt.keys())
yData = list(cnt.values())

# Calculate jitter
arrival_times = [pkt.time for pkt in packets if IP in pkt]
jitter = [arrival_times[i + 1] - arrival_times[i] for i in range(len(arrival_times) - 1)]

# Calculate throughput
total_bytes = sum(pkt[IP].len for pkt in packets if IP in pkt)
total_time = arrival_times[-1] - arrival_times[0]
throughput = total_bytes / total_time

# Calculate latency
ip_requests = {pkt[IP].dst: pkt.time for pkt in packets if IP in pkt}
latency = []

for pkt in packets:
    if IP in pkt:
        response_time = pkt.time
        ip_destination = pkt[IP].dst
        if ip_destination in ip_requests:
            latency.append(response_time - ip_requests[ip_destination])

# Display throughput
print(f"Throughput: {throughput} bytes  /second")

# Use make_subplots to create subplots with one row and two columns
fig = make_subplots(rows=1, cols=2, subplot_titles=['IP Destination Distribution', 'Jitter Distribution'])

# Add box chart for IP destination distribution
box_fig = px.area(x=xData, y=yData, title='Box Chart')
fig.add_trace(box_fig.data[0], row=1, col=1)

# Update coloraxes to remove color scale legend
fig.update_coloraxes(box_fig.layout.coloraxis, colorbar=dict(xanchor='left', thickness=15))

fig.update_yaxes(title_text='Count', row=1, col=1)
fig.update_xaxes(title_text='IP Destination', row=1, col=1)
fig.update_layout(plot_bgcolor='lavenderblush')
fig.data[0].line.color = 'lightgreen'



fig.update_layout(annotations=[dict(text=f'Throughput of the given network is - {throughput}', x=0.8, y=1.07, xref='paper', yref='paper', showarrow=False, font=dict(size=20, color='red'))])

# Add scatter plot for jitter distribution on the right side
fig.add_trace(px.scatter(x=range(len(jitter)), y=jitter).data[0], row=1, col=2)
fig.update_xaxes(title_text='Packet Index', row=1, col=2)
fig.update_yaxes(title_text='Jitter', row=1, col=2)

# Update layout (optional)
fig.update_layout(height=600, width=1000, showlegend=False)

# Show the combined graph
fig.show()

