import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

# ==============================
# 1. Load Data
# ==============================
df = pd.read_csv('not_real_data.csv')

# ==============================
# 2. KPIs
# ==============================
total_revenue = df['revenue'].sum()
total_sales = df['sales'].sum()
num_orders = len(df)
avg_order_value = total_revenue / num_orders if num_orders > 0 else 0

# ==============================
# 3. KPI Card Style
# ==============================
card_style = {
    'flex': '1',
    'backgroundColor': '#1e1e1e',
    'padding': '15px',
    'borderRadius': '12px',
    'textAlign': 'center',
    'boxShadow': '0 4px 10px rgba(0,0,0,0.3)'
}

# ==============================
# 4. Create Figures 
# ==============================

# Treemap
tree_df = df.groupby(['store_type', 'category']).agg({'revenue': 'sum', 'sales': 'sum'}).reset_index()
tree_df['All'] = 'Total Revenue'

fig1 = px.treemap(tree_df, path=['All', 'store_type', 'category'],
                  values='revenue', color='sales',
                  color_continuous_scale='RdBu',
                  template="plotly_dark")
fig1.update_traces(textinfo="label+value", texttemplate='%{label}<br>%{value:.3s} EGP')
fig1.update_layout(margin=dict(l=10, r=10, t=30, b=10), height=350)

# Bar
fig2 = px.bar(df.groupby('category')['sales'].sum().reset_index(),
             x='category', y='sales', color='category',
             template="plotly_dark")
fig2.update_layout(margin=dict(l=20, r=20, t=30, b=20),
                   yaxis_tickformat='.3s',
                   yaxis_ticksuffix=' ',
                   height=350)

# Donut
fig3 = px.pie(df, values='revenue', names='brand', hole=0.4,
             template="plotly_dark")
fig3.update_traces(textinfo='percent+label',
                   hovertemplate='Brand: %{label}<br>Revenue: %{value:.3s} ')
fig3.update_layout(margin=dict(l=20, r=20, t=30, b=20), height=350)

# Seasonal
season_sales = df.groupby(['season', 'category'])['sales'].sum().reset_index()
fig4 = px.bar(season_sales, x='season', y='sales', color='category', barmode='group',
              template="plotly_dark")
fig4.update_layout(margin=dict(l=20, r=20, t=30, b=20),
                   yaxis_tickformat='.3s',
                   yaxis_ticksuffix='',
                   height=350)

# ==============================
# 5. Initialize App
# ==============================
app = dash.Dash(__name__)
server = app.server

# ==============================
# 6. Layout
# ==============================
app.layout = html.Div(
    style={'backgroundColor': '#111111', 'padding': '20px', 'minHeight': '100vh'},
    children=[

        # Header
        html.Div([
            html.H1("Furniture Sales Dashboard (NOT REAL DATA)",
                    style={'textAlign': 'center', 'color': '#00d4ff', 'fontWeight': 'bold'}),
            html.P("All Figures in EGP - ",
                   style={'textAlign': 'center', 'color': '#ffffff', 'fontSize': '18px'})
        ]),

        # ==============================
        # KPIs 
        # ==============================
        html.Div(style={
            'display': 'flex',
            'justifyContent': 'space-between',
            'marginBottom': '25px',
            'gap': '15px'
        }, children=[

            html.Div([
                html.H4("Total Revenue", style={'color': '#aaa'}),
                html.H2(f"{total_revenue:,.0f} EGP", style={'color': '#00ff9f'})
            ], style=card_style),

            html.Div([
                html.H4("Total Sales", style={'color': '#aaa'}),
                html.H2(f"{total_sales:,.0f}", style={'color': '#00d4ff'})
            ], style=card_style),

            html.Div([
                html.H4("Orders", style={'color': '#aaa'}),
                html.H2(f"{num_orders}", style={'color': '#ffaa00'})
            ], style=card_style),

            html.Div([
                html.H4("Avg Order Value", style={'color': '#aaa'}),
                html.H2(f"{avg_order_value:,.0f} EGP", style={'color': '#ff4d6d'})
            ], style=card_style),
        ]),

        #figures
        html.Div(style={'maxWidth': '1400px', 'margin': '0 auto'}, children=[

            html.Div(style={'flex': '1'}, children=[
                dcc.Graph(figure=fig1)
            ]),

            html.Div(style={'flex': '1'}, children=[
                dcc.Graph(figure=fig2)
            ]),

            html.Div(style={'flex': '1'}, children=[
                dcc.Graph(figure=fig3)
            ]),

            html.Div(style={'flex': '1'}, children=[
                dcc.Graph(figure=fig4)
            ]),
        ])
    ]
)

# ==============================
# 7. Run
# ==============================
if __name__ == '__main__':
    app.run(debug=True, port=8055)