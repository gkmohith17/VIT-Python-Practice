import pandas as pd
from collections import Counter
import plotly
from scapy.all import*
import plotly.graph_objects as go
import os
    
def user_choice(choice,packets):
    if choice == 1:
        plot_ip_src(packets)
    if choice == 2:
        plot_ip_dst(packets)
    if choice == 5:
        plot_ether_hwsrc(packets)
    if choice == 8:
        plot_dport_port(packets)
    if choice == 10:
        plot_arp_src(packets)
    if choice == 12:
        plot_ether_type(packets)
    if choice == 9:
        plot_udp_len(packets)
    if choice == 11:
        plot_tcp_window(packets)
    if choice == 6:
        plot_ether_hwdst(packets)
    if choice == 3:
        plot_ip_len(packets)
    if choice == 4:
        plot_ip_ttl(packets)
    if choice == 7:
        plot_sport_port(packets)
    else:
        print("Wrong Choice")

def plot_ip_src(packets):
    srcIP=[]
    for pkt in packets:
        if IP in pkt:
            try:
                srcIP.append(pkt[IP].src)
            except:
                pass
    cnt=Counter(srcIP)
    xData=list(cnt.keys())
    yData=list(cnt.values())
    option = int(input("\nWhat kinda graph u want ?\n1.Bar\n2.Line\n3.Pie\n4. 3-D Graph"))
    if option == 1:
        fig=go.Figure(data=[go.Bar(x=xData, y=yData,marker=dict(color=yData,colorscale='Viridis'))])
        fig.update_layout(title='IP Source Occurence ')
        fig.show()
    if option == 2:
        fig=go.Figure(data=[go.Line(x=xData,y=yData,line=dict(color='black'))])
        fig.update_layout(title='Line Chart of IP Source Occurence',xaxis_title='IP Addres',yaxis_title='Count')
        fig.show()
    if option == 4:
        fig = go.Figure(data=go.Scatter3d(x=xData, y=yData, z=yData, mode='lines+markers', marker=dict(size=10)))
        fig.update_layout(title='IP Source Occurrence 3-D Graph')
        fig.show()
    if option == 3:
        fig = go.Figure(data=[go.Pie(headings=xData,values=yData)])
        fig.update_layout(title='IP Source Occurrence Pie Graph')
        fig.show()
    else:
        print("Type either of those")

def plot_ip_dst(packets):
    dstIP=[]
    for pkt in packets:
        if IP in pkt:
            try:
                dstIP.append(pkt[IP].dst)   
            except:
                pass
    cnt = Counter(dstIP)
    xData = list(cnt.keys())
    yData = list(cnt.values()) 
    option = int(input("Enter your choice of graph: \n1.Bar\n2.Pie\n"))
    if option == 1:
        fig = go.Figure(data=[go.Bar(x=xData,y=yData,marker=dict(color=yData,colorscale='Cividis'))])
        fig.update_layout(title='IP Destination Address Occurance Bar Chart')
        fig.show()
    if option == 2:
        fig = go.Figure(data=[go.Pie(labels=xData,values=yData)])
        fig.update_layout(title='IP Destinatoin Address Occurance Pie Chart')
        fig.show()
    if option == 3:
        fig =  go.Figure(data=[go.Line(x=xData,y=yData,line=dict(color='red'))])
        fig.update_layout(title='IP Destination ADdress Occurance Line Graph')
    else:
        print("Choose from the above")

def plot_ether_hwsrc(packets):
    s=[]
    for pkt in packets:
        if Ether in pkt:
            try:
                s.append(pkt[Ether].hwsrc)
            except:
                pass
    cnt=Counter(s)
    xData=list(cnt.keys())
    yData=list(cnt.values())
    option = int(input("Enter the type of graph you want \n1.Bar\n2.Pie\n3.Line"))
    if option == 1:
        fig=go.Figure(data=[go.Bar(x=xData,y=yData)])
        fig.update_layout(title='Ether Hardware Source Address Count Bar Graph')
        fig.show()
    if option == 2:
        fig = go.Figure(data=[go.Pie(labels=xData,values=yData)])
        fig.update_layout(title='Ether Hardware Source Address Count Pie Graph')
        fig.show()
    if option == 3:
        fig = go.Figure(data=[go.Line(x=xData,y=yData,line=dict(color='yellow'))])
        fig.update_layout(title='Ether Hardware Source Address Count Line Graph')
    else:
        print("Choose between those two")

def plot_dport_port(packets):
    counttt=0
    s=[]
    for pkt in packets:
        if TCP in pkt:
            try:
                s.append(pkt[TCP].dport)
                counttt +=1
            except:
                pass
    col_count = Counter(s) 
    data = {'Port': list(col_count.keys()), 'Count': list(col_count.values())}
    fig = go.Figure(data=[go.Sunburst(labels=data['Port'],parents=['']*len(data['Port']),values=data['Count'])])
    fig.update_layout(title='Sunburts Chart for TCP Ports Occurence  ')
    fig.show()

def plot_arp_src(packets):
    s=[]
    for pkt in packets:
        if ARP in pkt:
            try:
                s.append(pkt[ARP].psrc)
            except:
                pass
    col_count = Counter(s)
    #print(col_count)
    counts = list(col_count.keys())
    headings = list(col_count.values())
    fig = go.Figure(data=go.Scatter3d(x=headings, y=counts, z=counts, mode='lines+markers', marker=dict(size=10)))
    fig.update_layout(scene=dict(xaxis_title='Count', yaxis_title='Heading', zaxis_title='Heading'))
    fig.update_layout(title='ARP Source and its count')
    fig.show()

def plot_ether_type(packets):
    s=[]
    for pkt in packets:
        if Ether in pkt:
            try:
                s.append(pkt[Ether].type)
            except:
                pass
    col_count = Counter(s)
    headings = list(col_count.keys())
    counts = list(col_count.values())
    option = int(input("Enter the type of graph to be plotted: \n1.Pie\n2.Bar\n"))
    if option == 1:
        fig = go.Figure(data=[go.Pie(labels=headings, values=counts,hole=0.5)])
        fig.update_layout(title_text='Ether Type to Count Pie Graph',title_x=0.5)
        fig.show()
    if option == 2:
        fig = go.Figure(data=[go.Bar(x=headings,y=counts)])
        fig.update_layout(title='Ether Type to Count Bar Graph')
        fig.show()
    else:
        print("Choose either one of them")

def plot_udp_len(packets):
    s=[]
    for pkt in packets:
        if UDP in pkt:
            try:
                s.append(pkt[UDP].len)
            except:
                pass
    col_count = Counter(s)
    #print(col_count)
    headings = list(col_count.keys())
    counts = list(col_count.values())
    fig = go.Figure(data=[go.Pie(labels=headings,values=counts)])
    fig.show()

def plot_tcp_window(packets):
    s=[]
    for pkt in packets:
        if TCP in pkt:
            try:
                s.append(pkt[TCP].window)
            except:
                pass
    col_count = Counter(s)
    headings = list(col_count.keys())
    counts = list(col_count.values())
    #fig = go.Figure(data=[go.Pie(labels=headings,values=counts)])
    fig = go.Figure(data=[go.Line(x=headings,y=counts)])
    fig.show()

def plot_ether_hwdst(packets):
    s=[]
    for pkt in packets:
        if Ether in pkt:
            try:
                s.append(pkt[Ether].hwdst)
            except:
                pass
    cnt=Counter(s)
    xData=list(cnt.keys())
    yData=list(cnt.values())
    print(yData)
    option = int(input("Enter the type of graph you want to plot it in: \n1.Bar\n2.LIne\n"))
    if option == 1:
        fig=go.Figure(data=[go.Bar(x=xData,y=yData)])
        fig.update_layout(title='Ether Hardware Destination Address Count')
        fig.show()
    if option == 2:
        fig= go.Figure(data=[go.Line(x=xData,y=yData)])
        fig.show()

def plot_ip_len(packets):
    s=[]
    for pkt in packets:
        if IP in pkt:
            try:
                s.append(pkt[IP].len)
            except:
                pass
    col_count = Counter(s)
    headings = list(col_count.keys())
    counts = list(col_count.values())
    option = int(input("Enter your type of graph \n1.Bar\n2.Pie\n"))
    if option == 1:
        fig = go.Figure(data=[go.Bar(y=headings,x=counts,marker=dict(color=counts,colorscale='Magma'))])
        fig.update_layout(title='Occurrence IP Length ',xaxis='IP Len',yaxis='Count')
        fig.show()
    if option == 2:
        fig = go.Figure(data=[go.Pie(labels=headings,values = counts)])
        fig.update_layout(title='Occurrence IP Length')
        fig.show()
    else:
        print("Choose between those two")

def plot_ip_ttl(packets):
    s=[]
    for pkt in packets:
        if IP in pkt:
            try:
                s.append(pkt[IP].ttl)
            except:
                pass
    col_count = Counter(s)
    headings = list(col_count.keys())
    counts = list(col_count.values())
    option = int(input("Enter the type of graph to be plotted \n1.Bar\n2.Pie\n3.Line\n"))
    if option == 1:
        fig = go.Figure(data=[go.Bar(y=headings,x=counts)])
        fig.update_layout(title='Bar Graph of IP Time to Live')
        fig.show()
    if option == 2:
        fig=go.Figure(data=[go.Pie(labels=headings,values=counts)])
        fig.update_layout(title='Pie Graph of IP Time to Live')
        fig.show()
    if option == 3:
        fig=go.Figure(data=[go.Line(x=headings,y=counts,line=dict(color='red',width=5,dash='dot'))])
        fig.update_layout(title='IP Time to Live')
        fig.show()

def plot_sport_port(packets):
    counttt=0
    s=[]
    for pkt in packets:
        if TCP in pkt:
            try:
                s.append(pkt[TCP].sport)
                counttt +=1
            except:
                pass
    col_count = Counter(s) 
    xData = list(col_count.keys())
    yData = list(col_count.values())
    fig = go.Figure(data=[go.Sunburst(labels=xData,parents=['']*len(xData),values=yData)])
    fig.update_layout(title='Sunburts Chart for TCP Sender Ports Occurence')
    fig.show()

def plot_graph(choice,option,xData,yData):
    if option == 1:
        fig = go.Figure(data=[go.Bar(x=xData,y=yData,marker=dict(color='Magme'))])
        fig.update_layout(xaxis_title='IP Source Address',yaxis_title='Count')
    if option == 2:
        fig=go.Figure(data=[go.Line(x=xData,y=yData,line=dict(color='red',width=5,dash='das+dots'))])
    if option == 3:
        fig=go.Figure(data=[go.Pie(labels=xData,values=yData)])
    if option == 4:
        fig=go.Figure(data=[go.Pie(labels=xData,values=yData,hole=0.5)])
    if option == 5:
        fig = go.Figure(data=[go.Sunburst(labels=xData,parents=['']*len(xData),values=yData)])
    if option == 6:
        fig = go.Figure(data=go.Scatter3d(x=xData, y=yData, z=yData, mode='lines+markers', marker=dict(size=10)))
    if option > 7:
        return 

    if choice == 1:
        fig.update_layout(title='IP Source Occurence Chart')
    if choice == 2:
        fig.update_layout(title='IP Destination Occurence Chart',xaxis_title='IP Destination Address',yaxis_title='Count')
    if choice == 3:
        fig.update_layout(title='IP Length Occurence Chart',xaxis_title='IP Length Address',yaxis_title='Count')
    if choice == 4:
        fig.update_layout(title='Packet Time to Live Occurence Chart',xaxis_title='Time to Live',yaxis_title='Count')
    if choice == 5:
        fig.update_layout(title='Sender Hardware Address Occurence Chart',xaxis_title='Sender Hardware Address',yaxis_title='Count')
    if choice == 6:
        fig.update_layout(title='Target Hardware Address Occurrence Chart',xaxis_title='Target Hardware Address',yaxis_title='Count')
    if choice == 7:
        fig.update_layout(title='Sender Ports Occurence Chart',xaxis_title='Sender Ports',yaxis_title='Count')
    if choice == 8:
        fig.update_layout(title='Destination Ports Occurence Chart',xaxis_title='Destination Ports',yaxis_title='Count')
    if choice == 9:
        fig.update_layout(title='UDP Length Occurence Chart',xaxis_title='UDP Length',yaxis_title='Count')
    if choice == 10:
        fig.update_layout(title='ARP Source Occurence Chart')
    if choice == 11:
        fig.update_layout(title='TCP Window Occurrence Chart')  


address = input("Enter the file name stored in the folder with the extension: ")
if os.path.exists(address):
    packets = rdpcap(address)
    print("\nChoose your Network Parameter for the Occurance Plot: ")
    print("\n1.IP Source Address\t\t2.IP Destination Address\n3.IP Length\
    \t\t\t4.Packet's Time To Live\n5.Sender Hardware Address   \t6.Target Hardware Address\
    \n7.Sender Ports\t\t\t8.Destination Ports\n9.UDP Length\
    \t\t10.ARP Source\n11.TCP Window\t\t\t12.Ether Type")
    while True:
        ch = int(input("\nEnter you choice to count the occurence: \n\t**Enter 0 to exit**\n"))
        if(ch!=0):
            user_choice(ch,packets)
        else:
            print("\t---- Thank you ----")
            break
else:
    print("\n\t\t**The file doesn't exist in this directory, please change the file location or check the file name**") 
    print("\n(File Name to be given like user_file_name.pcap)\n")
