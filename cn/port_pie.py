from scapy.all import*
from collections import Counter
#import plotly
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go

packets = rdpcap('project3.pcap') #accessing your file from the folder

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
print(col_count)  


headings = list(col_count.keys())   #here the keys of the dictonary is being listed to a list called "headings"
counts = list(col_count.values())   #here the values of the dictonary is being listed to a list called "values"



fig = go.Figure(data=[go.Pie(labels=headings, values=counts)])  #here the chart is being printed using plotgraph 


# showing the plot
fig.show()                                    #here the figure is being printted in a local address using HTML
"""temp = []

xData=[]
yData=[]
zData=[]    
for i in s:
    if i not in zData: zData.append(i)  

for j in zData:
    print(j)

for color in zData:
        xData.append(color)
        yData.append(col_count[color])
        
import plotly.express as px
import pandas as pd

df =  pd.DataFrame(col_count,columns=['Colours','Count'])
# plotting the pie chart
fig = px.pie(df, values="Colours", names="Count")

# showing the plot
fig.show()

plotly.offline.plot({
"data":[  plotly.graph_objs.Bar( x=xData, y=yData) ]
})

plotly.offline.plot({
   "data":[plotly.graph_objs.Bar(x=xData, y=yData)],
"layout":plotly.graph_objs.Layout(title="Source IP Occurrence",
xaxis=dict(title="Src IP"),
       yaxis=dict(title="Count"))})
#print("hi this is count = ",counttt)
cnt=Counter()

for ip in s:
    cnt[ip] += 1

xData=[]
yData=[]
for ip, count in cnt.most_common():
    xData.append(ip)
    yData.append(count)"""