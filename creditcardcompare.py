import plotly.graph_objects as go
import json

with open("cards.json", "r") as f:
    cards = json.load(f)



#categories = ["Reward", "Travel", "Annual Fee", "APR", "Signup Bonus", "Foreign Transaction Fee"]
categories = [key for key in cards[0].keys() if key != "card"]

def normalize_fee(value):
    max_fee = 1000
    value = min (value, max_fee)
    return (1 - value / max_fee ) * 100

def normalize_apr(value):
    max_apr = 31
    value = min(value, max_apr)   
    score = (1 - (value / max_apr)) * 100
    return max(min(score, 100), 0)  


def normalize_signup_bonus(value):
    max_bonus = 750
    value = min(value , max_bonus)
    return (value/max_bonus) * 100

def normalize_reward(value):
    max_reward = 5
    value = min(value, max_reward)
    return (value / max_reward) * 100

def normalize_fts(value):
    max_fts = 3
    value = min(value, max_fts)
    return (1 - value/ max_fts)*100

def normalize_travel(value):
    max_travel = 10
    value = min(value, max_travel)
    return (value/ max_travel)*100

def normalize(card, feature):
    val = card[feature]
    if feature == "Annual Fee":
        return normalize_fee(val)
    elif feature == "APR":
        return normalize_apr(val)
    elif feature == "Signup Bonus":
        return normalize_signup_bonus(val)
    elif feature == "Reward":  
        return normalize_reward(val)
    elif feature == "Travel":
        return normalize_travel(val)
    elif feature == "Foreign Transaction Fee":
        return normalize_fts(val)
    else:
        return val

fig = go.Figure()

for card in cards:
    values = [normalize(card, feature) for feature in categories]
    values += values[:1]

    hover_texts = [f"{card['card']}<br>{feature}: {card[feature]} (Score: {normalize(card, feature):.1f})"
                   for feature in categories 
    
    ]

    hover_texts += hover_texts[:1]

    fig.add_trace(go.Scatterpolar(
        r=values,
        theta= categories + categories[:1],
        fill='toself',
        name=card["card"],
        text = hover_texts,
        hovertemplate="%{text}<extra></extra>"
    ))

fig.update_layout(
    title="Capital One Credit Card Comparison - Sider Chart",
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, 100]
        )
    ),
    showlegend=True,
    legend=dict(itemclick="toggleothers") #clicked legend only visible 
)

# Save interactive plot to HTML file
fig.write_html("credit_card_comparison.html")

# Also display plot in browser (optional)
fig.show()

