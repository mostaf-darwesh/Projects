app=Dash()

app.layout=html.Div([
  html.Div(className='row',children=('Dashboard for customer_name with price'),
   style={'textAlign':'center','color':'black','fontSize':30}),
  
  dcc.Dropdown(
      id='ATC_id',
      options=Revenue_for_each_ATC['ATC'],
      value='R03',
      style={'width':'200px'},
      multi=True
  ),
  
  dcc.RadioItems(
    id='chart_type',
    options=[
        {'label': 'Bar Chart', 'value': 'bar'},
        {'label': 'Line Chart', 'value': 'line'}
    ],
    value='bar',
    inline=True
),
  
  
  
  dcc.DatePickerRange(
    id='date_id',
    min_date_allowed=df['datum'].min(),
    max_date_allowed=df['datum'].max(),
    start_date=df['datum'].min(),
    end_date=df['datum'].max()
  ),
  
  dcc.Graph(figure={},id='figure_id')
   
])

@callback(
  Output(component_id='figure_id',component_property='figure'),
  Input(component_id='ATC_id',component_property='value'),
  Input(component_id='chart_type',component_property='value'),
  Input('date_id','start_date'),
  Input('date_id','end_date')
)

def update_graph(ATC_value,chart_value,start_value,end_value):
  if isinstance(ATC_value,str):
    ATC_value=[ATC_value]
    
  mask=(
    (df['ATC'].isin(ATC_value))&
    (df['datum']>=start_value)&
    (df['datum']<=end_value)
  )  
  filterr=df[mask]
  date_price=df.groupby('month_year')['Price_After_Discount'].sum().reset_index()
  
  
  customer_sales=filterr.groupby('customer_name')['Price_After_Discount'].sum().reset_index()

  
  if chart_value=='bar':
    fig=px.bar(
        customer_sales,
        x='customer_name',
        y='Price_After_Discount',
        labels={'x':'customer_name','y':'Price_After_Discount'},
        title='Dashboard for customer_name with price',
        color='customer_name',
        text='Price_After_Discount'
    )  
    
    fig.update_traces(
    textposition='outside', 
    hovertemplate="<b>customer_name:</b> %{x}<br>" +
     "<b>sum price:</b> %{y:.4s}<br>" +
      "<extra></extra>"
  )    
  
    fig.update_yaxes(tickformat=".2s")
  else:
      fig=px.line(date_price,x='month_year',y='Price_After_Discount',markers=True) 
      fig.update_traces(text=date_price['Price_After_Discount'], textposition='top center')  
      
  
  return fig
    
if __name__=='__main__':
  app.run(debug=True)      
      


