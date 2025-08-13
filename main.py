import nasdaqdatalink
import pandas as pd
import pygal
from flask import Flask, render_template


pd.set_option('display.max_rows', 500)
pd.set_option('display.max_columns', 12)
pd.set_option('display.width', 400)

nasdaqdatalink.ApiConfig.api_key = '9QZyPQ5r75WWnUHgzNhW'
TVTVR_data=nasdaqdatalink.get_table('QDL/BCHAIN',code='TVTVR')

#print(TVTVR_data)

print(TVTVR_data.iloc[0,:]) #first row

#an empty list to store the data
TVTVR_list =[]

for index,row in TVTVR_data.iterrows():
  #Convert the timestamp to the date format as %Y-%m-%d
  date=row[1].strftime('%Y-%m-%d')
  TVTVR_list.append((date,row[2]))

  #Extract seperate from the list for date and values
  date,value = zip(*TVTVR_list)

#Create a line chart using pygal
  chart = pygal.Line(
    x_label_rotation=45,
    show_legend=True,
    show_minor_x_labels=False,
    x_labels_major_every=300,
)
  chart.title ='Bitcoin Trade Volume Vs Bitcoin Transaction Volume Ratio'
  chart.x_labels = date
  chart.y_title = 'TVTVR Ratio'
  chart.add('Values',value)
  
chart.render_to_file("static/images/bitcoin_trade_volume_Vs_bitcoin_transaction_volume_ratio.svg")

#---------------------------------------------------------------------------------------------------------------------------------------------
# Fetch BCDDC
BCDDC_data = nasdaqdatalink.get_table('QDL/BCHAIN', code='BCDDC')
print(BCDDC_data.iloc[0, :])  # Print first row

# Prepare the list
BCDDC_list = []
for index, row in BCDDC_data.iterrows():
    date = row[1].strftime('%Y-%m-%d')
    BCDDC_list.append((date, row[2]))

# Separate date and value for chart
dates, values = zip(*BCDDC_list)

# Convert values to millions
values_in_millions = []
for v in values:
    values_in_millions.append(v/1000000)

# Create the chart for BCDDC only
chart = pygal.Line(
    x_label_rotation=45,
    show_legend=True,
    show_minor_x_labels=False,
    x_labels_major_every=300,
)
chart.title = 'Bitcoin Days Destroyed (Cumulative)'
chart.x_labels = dates
chart.y_title = 'Cumulative Coin Days Destroyed (millions)'
chart.add('BCDDC', values_in_millions)

# Save chart
chart.render_to_file("static/images/bitcoin_days_destroyed_cumulative.svg")

#---------------------------------------------------------------------------------------------------------------------------------------------

app=Flask(__name__, template_folder='templates')

@app.route('/')
def index():
    return render_template("index.html")

if __name__=='__main__':
    app.run(host='127.0.0.1', debug=True)