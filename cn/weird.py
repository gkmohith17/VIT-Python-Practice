"""import plotly.graph_objects as go
from collections import Counter

# Example data
data = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']

# Count values using Counter function
counted_data = Counter(data)

# Extract heading values and count values into separate lists
headings = list(counted_data.keys())
counts = list(counted_data.values())

# Create a pie chart using Plotly
fig = go.Figure(data=[go.Pie(labels=headings, values=counts)])

# Set chart title
fig.update_layout(title='Fruit Counts')

# Show the chart
fig.show()"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots

trace1 = go.Bar(x=df[cat], y=df[num], name=num, marker=dict(color='rgb(34,163,192)'))
trace2 = go.Scatter(x=df[cat], y=df['cumulative_perc'], name='Cumulative Percentage', yaxis='y2')

fig = make_subplots(specs=[[{"secondary_y": True}]])
fig.add_trace(trace1)
fig.add_trace(trace2, secondary_y=True)
fig['layout'].update(height=600, width=800, title=title, xaxis=dict(tickangle=-90))
iplot(fig)

