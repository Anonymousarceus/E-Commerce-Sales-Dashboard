"""
dashboard.py
────────────
Interactive E-Commerce Sales Dashboard built with Plotly Dash.
Run:  python dashboard/dashboard.py
Then open http://127.0.0.1:8050 in your browser.
"""

import os
import sys
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, html, dcc, Input, Output, callback

# ──────────────────────────── DATA LOADING ──────────────────────────────
DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed', 'ecommerce_sales_cleaned.csv')

def load_data():
    df = pd.read_csv(DATA_PATH, parse_dates=['Order Date', 'Ship Date'])
    return df

df = load_data()

# ──────────────────────────── COLOUR PALETTE ────────────────────────────
COLORS = {
    'bg':        '#0f1117',
    'card':      '#1a1c23',
    'accent':    '#636efa',
    'positive':  '#00cc96',
    'negative':  '#ef553b',
    'text':      '#e8e8e8',
    'muted':     '#8c8c8c',
}
CATEGORY_COLORS = px.colors.qualitative.Set2

# ──────────────────────────── HELPER FUNS ───────────────────────────────
def kpi_card(title, value, delta=None):
    """Return a styled KPI card as a Dash html Div."""
    delta_el = []
    if delta is not None:
        color = COLORS['positive'] if delta >= 0 else COLORS['negative']
        arrow = '▲' if delta >= 0 else '▼'
        delta_el = [html.Span(f" {arrow} {abs(delta):.1f}%",
                              style={'color': color, 'fontSize': '14px', 'marginLeft': '8px'})]
    return html.Div([
        html.P(title, style={'color': COLORS['muted'], 'margin': '0 0 4px 0', 'fontSize': '13px',
                              'textTransform': 'uppercase', 'letterSpacing': '1px'}),
        html.H3([f"{value}"] + delta_el,
                 style={'color': COLORS['text'], 'margin': 0, 'fontSize': '28px', 'fontWeight': '600'}),
    ], style={
        'backgroundColor': COLORS['card'],
        'borderRadius': '10px',
        'padding': '20px 24px',
        'flex': '1',
        'minWidth': '180px',
        'boxShadow': '0 2px 8px rgba(0,0,0,0.3)',
    })


# ──────────────────────────── APP LAYOUT ────────────────────────────────
app = Dash(__name__)
app.title = "E-Commerce Sales Dashboard"

app.layout = html.Div(style={'backgroundColor': COLORS['bg'], 'minHeight': '100vh',
                              'fontFamily': 'Segoe UI, Roboto, sans-serif', 'padding': '20px 30px'}, children=[

    # ── Header
    html.Div([
        html.H1("📊 E-Commerce Sales Dashboard",
                style={'color': COLORS['text'], 'margin': 0, 'fontSize': '26px'}),
        html.P("Interactive business intelligence · Revenue · Profit · Trends",
               style={'color': COLORS['muted'], 'margin': '4px 0 0 0', 'fontSize': '13px'}),
    ], style={'marginBottom': '20px'}),

    # ── Filters
    html.Div([
        html.Div([
            html.Label("Year", style={'color': COLORS['muted'], 'fontSize': '12px'}),
            dcc.Dropdown(
                id='filter-year',
                options=[{'label': 'All', 'value': 'All'}] +
                        [{'label': str(y), 'value': y} for y in sorted(df['Year'].unique())],
                value='All',
                clearable=False,
                style={'width': '130px'},
            ),
        ], style={'marginRight': '16px'}),

        html.Div([
            html.Label("Region", style={'color': COLORS['muted'], 'fontSize': '12px'}),
            dcc.Dropdown(
                id='filter-region',
                options=[{'label': 'All', 'value': 'All'}] +
                        [{'label': r, 'value': r} for r in sorted(df['Region'].unique())],
                value='All',
                clearable=False,
                style={'width': '140px'},
            ),
        ], style={'marginRight': '16px'}),

        html.Div([
            html.Label("Category", style={'color': COLORS['muted'], 'fontSize': '12px'}),
            dcc.Dropdown(
                id='filter-category',
                options=[{'label': 'All', 'value': 'All'}] +
                        [{'label': c, 'value': c} for c in sorted(df['Category'].unique())],
                value='All',
                clearable=False,
                style={'width': '170px'},
            ),
        ], style={'marginRight': '16px'}),

        html.Div([
            html.Label("Segment", style={'color': COLORS['muted'], 'fontSize': '12px'}),
            dcc.Dropdown(
                id='filter-segment',
                options=[{'label': 'All', 'value': 'All'}] +
                        [{'label': s, 'value': s} for s in sorted(df['Segment'].unique())],
                value='All',
                clearable=False,
                style={'width': '160px'},
            ),
        ]),
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'gap': '6px', 'marginBottom': '20px'}),

    # ── KPI Cards
    html.Div(id='kpi-row', style={'display': 'flex', 'gap': '16px', 'flexWrap': 'wrap',
                                   'marginBottom': '24px'}),

    # ── Charts Row 1
    html.Div([
        html.Div([dcc.Graph(id='chart-revenue-trend')],
                 style={'flex': '2', 'minWidth': '400px'}),
        html.Div([dcc.Graph(id='chart-category-pie')],
                 style={'flex': '1', 'minWidth': '300px'}),
    ], style={'display': 'flex', 'gap': '16px', 'flexWrap': 'wrap', 'marginBottom': '16px'}),

    # ── Charts Row 2
    html.Div([
        html.Div([dcc.Graph(id='chart-region-bar')],
                 style={'flex': '1', 'minWidth': '300px'}),
        html.Div([dcc.Graph(id='chart-profit-margin')],
                 style={'flex': '1', 'minWidth': '300px'}),
    ], style={'display': 'flex', 'gap': '16px', 'flexWrap': 'wrap', 'marginBottom': '16px'}),

    # ── Charts Row 3
    html.Div([
        html.Div([dcc.Graph(id='chart-top-products')],
                 style={'flex': '1', 'minWidth': '300px'}),
        html.Div([dcc.Graph(id='chart-segment-sales')],
                 style={'flex': '1', 'minWidth': '300px'}),
    ], style={'display': 'flex', 'gap': '16px', 'flexWrap': 'wrap', 'marginBottom': '16px'}),

    # ── Charts Row 4
    html.Div([
        html.Div([dcc.Graph(id='chart-quarterly-heatmap')],
                 style={'flex': '1', 'minWidth': '400px'}),
        html.Div([dcc.Graph(id='chart-discount-analysis')],
                 style={'flex': '1', 'minWidth': '300px'}),
    ], style={'display': 'flex', 'gap': '16px', 'flexWrap': 'wrap', 'marginBottom': '16px'}),

    # ── Footer
    html.Div([
        html.P("E-Commerce Sales Dashboard · Built with Python, Pandas & Plotly Dash",
               style={'color': COLORS['muted'], 'fontSize': '12px', 'textAlign': 'center',
                      'margin': '30px 0 10px 0'}),
    ]),
])


# ──────────────────────────── CALLBACKS ─────────────────────────────────
def apply_filters(year, region, category, segment):
    dff = df.copy()
    if year != 'All':
        dff = dff[dff['Year'] == year]
    if region != 'All':
        dff = dff[dff['Region'] == region]
    if category != 'All':
        dff = dff[dff['Category'] == category]
    if segment != 'All':
        dff = dff[dff['Segment'] == segment]
    return dff


def chart_layout(title):
    return dict(
        template='plotly_dark',
        paper_bgcolor=COLORS['card'],
        plot_bgcolor=COLORS['card'],
        title=dict(text=title, font=dict(size=15, color=COLORS['text'])),
        margin=dict(l=40, r=20, t=50, b=40),
        font=dict(color=COLORS['text'], size=11),
    )


@callback(
    Output('kpi-row', 'children'),
    Output('chart-revenue-trend', 'figure'),
    Output('chart-category-pie', 'figure'),
    Output('chart-region-bar', 'figure'),
    Output('chart-profit-margin', 'figure'),
    Output('chart-top-products', 'figure'),
    Output('chart-segment-sales', 'figure'),
    Output('chart-quarterly-heatmap', 'figure'),
    Output('chart-discount-analysis', 'figure'),
    Input('filter-year', 'value'),
    Input('filter-region', 'value'),
    Input('filter-category', 'value'),
    Input('filter-segment', 'value'),
)
def update_dashboard(year, region, category, segment):
    dff = apply_filters(year, region, category, segment)

    if dff.empty:
        empty = go.Figure().update_layout(**chart_layout("No data"))
        return [html.P("No data for selected filters", style={'color': COLORS['muted']})], \
               empty, empty, empty, empty, empty, empty, empty, empty

    # ── KPIs
    total_revenue = dff['Sales'].sum()
    total_profit  = dff['Profit'].sum()
    profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0
    total_orders  = dff['Order ID'].nunique()
    avg_order_val = total_revenue / total_orders if total_orders else 0

    kpi_cards = [
        kpi_card("Total Revenue",  f"${total_revenue:,.0f}"),
        kpi_card("Total Profit",   f"${total_profit:,.0f}"),
        kpi_card("Profit Margin",  f"{profit_margin:.1f}%"),
        kpi_card("Total Orders",   f"{total_orders:,}"),
        kpi_card("Avg Order Value", f"${avg_order_val:,.0f}"),
    ]

    # ── 1. Revenue Trend (Monthly)
    monthly = dff.groupby('YearMonth').agg(Revenue=('Sales', 'sum'),
                                            Profit=('Profit', 'sum')).reset_index()
    monthly = monthly.sort_values('YearMonth')
    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(x=monthly['YearMonth'], y=monthly['Revenue'],
                                   mode='lines+markers', name='Revenue',
                                   line=dict(color=COLORS['accent'], width=2),
                                   marker=dict(size=4)))
    fig_trend.add_trace(go.Scatter(x=monthly['YearMonth'], y=monthly['Profit'],
                                   mode='lines+markers', name='Profit',
                                   line=dict(color=COLORS['positive'], width=2),
                                   marker=dict(size=4)))
    fig_trend.update_layout(**chart_layout("📈 Monthly Revenue & Profit Trend"))
    fig_trend.update_xaxes(tickangle=-45, dtick=3)

    # ── 2. Category Pie
    cat_sales = dff.groupby('Category')['Sales'].sum().reset_index()
    fig_pie = px.pie(cat_sales, values='Sales', names='Category',
                     color_discrete_sequence=CATEGORY_COLORS,
                     hole=0.45)
    fig_pie.update_layout(**chart_layout("🧩 Sales by Category"))
    fig_pie.update_traces(textinfo='percent+label', textfont_size=11)

    # ── 3. Region Bar
    region_data = dff.groupby('Region').agg(
        Revenue=('Sales', 'sum'), Profit=('Profit', 'sum')).reset_index()
    region_data = region_data.sort_values('Revenue', ascending=True)
    fig_region = go.Figure()
    fig_region.add_trace(go.Bar(y=region_data['Region'], x=region_data['Revenue'],
                                name='Revenue', orientation='h',
                                marker_color=COLORS['accent']))
    fig_region.add_trace(go.Bar(y=region_data['Region'], x=region_data['Profit'],
                                name='Profit', orientation='h',
                                marker_color=COLORS['positive']))
    fig_region.update_layout(**chart_layout("🗺️ Revenue & Profit by Region"),
                             barmode='group')

    # ── 4. Profit Margin by Sub-Category
    sub_margin = dff.groupby('Sub-Category').agg(
        Sales=('Sales', 'sum'), Profit=('Profit', 'sum')).reset_index()
    sub_margin['Margin'] = (sub_margin['Profit'] / sub_margin['Sales'] * 100).round(1)
    sub_margin = sub_margin.sort_values('Margin', ascending=True)
    colors = [COLORS['positive'] if m >= 0 else COLORS['negative'] for m in sub_margin['Margin']]
    fig_margin = go.Figure(go.Bar(
        y=sub_margin['Sub-Category'], x=sub_margin['Margin'],
        orientation='h', marker_color=colors,
        text=sub_margin['Margin'].apply(lambda x: f"{x:.1f}%"),
        textposition='outside',
    ))
    fig_margin.update_layout(**chart_layout("💰 Profit Margin by Sub-Category"))

    # ── 5. Top 10 Products by Revenue
    top_prod = dff.groupby('Product Name')['Sales'].sum().nlargest(10).reset_index()
    top_prod = top_prod.sort_values('Sales', ascending=True)
    fig_top = go.Figure(go.Bar(
        y=top_prod['Product Name'], x=top_prod['Sales'],
        orientation='h', marker_color=COLORS['accent'],
        text=top_prod['Sales'].apply(lambda x: f"${x:,.0f}"),
        textposition='outside',
    ))
    fig_top.update_layout(**chart_layout("🏆 Top 10 Products by Revenue"))

    # ── 6. Segment Sales Breakdown
    seg_data = dff.groupby('Segment').agg(
        Revenue=('Sales', 'sum'), Orders=('Order ID', 'nunique')).reset_index()
    fig_seg = go.Figure()
    fig_seg.add_trace(go.Bar(x=seg_data['Segment'], y=seg_data['Revenue'],
                             name='Revenue', marker_color=COLORS['accent']))
    fig_seg.add_trace(go.Scatter(x=seg_data['Segment'], y=seg_data['Orders'],
                                 name='Orders', yaxis='y2',
                                 mode='lines+markers',
                                 line=dict(color=COLORS['positive'], width=3),
                                 marker=dict(size=8)))
    fig_seg.update_layout(
        **chart_layout("👥 Sales & Orders by Segment"),
        yaxis2=dict(overlaying='y', side='right', showgrid=False,
                    title='Orders', title_font=dict(color=COLORS['positive']),
                    tickfont=dict(color=COLORS['positive'])),
    )

    # ── 7. Quarterly Heatmap (Year × Quarter)
    heat = dff.groupby(['Year', 'Quarter'])['Sales'].sum().reset_index()
    heat_pivot = heat.pivot(index='Year', columns='Quarter', values='Sales').fillna(0)
    fig_heat = go.Figure(go.Heatmap(
        z=heat_pivot.values,
        x=[f"Q{q}" for q in heat_pivot.columns],
        y=heat_pivot.index.astype(str),
        colorscale='Blues',
        text=[[f"${v:,.0f}" for v in row] for row in heat_pivot.values],
        texttemplate="%{text}",
        textfont=dict(size=11),
    ))
    fig_heat.update_layout(**chart_layout("📅 Quarterly Revenue Heatmap"))

    # ── 8. Discount Impact Analysis
    disc = dff.groupby('Discount Bucket', observed=True).agg(
        Avg_Margin=('Profit Margin (%)', 'mean'),
        Total_Sales=('Sales', 'sum'),
    ).reset_index()
    fig_disc = go.Figure()
    fig_disc.add_trace(go.Bar(x=disc['Discount Bucket'].astype(str), y=disc['Total_Sales'],
                              name='Total Sales', marker_color=COLORS['accent']))
    fig_disc.add_trace(go.Scatter(x=disc['Discount Bucket'].astype(str), y=disc['Avg_Margin'],
                                  name='Avg Margin %', yaxis='y2',
                                  mode='lines+markers',
                                  line=dict(color=COLORS['negative'], width=3),
                                  marker=dict(size=8)))
    fig_disc.update_layout(
        **chart_layout("🏷️ Discount Impact on Sales & Margins"),
        yaxis2=dict(overlaying='y', side='right', showgrid=False,
                    title='Avg Margin %', title_font=dict(color=COLORS['negative']),
                    tickfont=dict(color=COLORS['negative'])),
    )

    return kpi_cards, fig_trend, fig_pie, fig_region, fig_margin, fig_top, fig_seg, fig_heat, fig_disc


# ──────────────────────────── MAIN ──────────────────────────────────────
if __name__ == '__main__':
    print("🚀  Starting E-Commerce Sales Dashboard at http://127.0.0.1:8050")
    app.run(debug=True, host='127.0.0.1', port=8050)
