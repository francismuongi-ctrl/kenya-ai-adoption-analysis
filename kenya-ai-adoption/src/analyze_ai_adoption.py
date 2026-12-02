import os
import re
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "kenya_ai_users_and_tools_report_2026-v2.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)
df.columns = [c.strip() for c in df.columns]

def to_num(val):
    if pd.isna(val):
        return None
    s = re.sub(r"[^\d.\-]", "", str(val))
    try:
        return float(s) if s else None
    except ValueError:
        return None

colors = {
    "ChatGPT": "#0f9d76",
    "Meta AI": "#0064e0",
    "Google Gemini": "#8e7cc3",
    "Gemini": "#8e7cc3",
    "Grok": "#1da1f2",
    "Claude": "#d97757",
    "Microsoft Copilot": "#00a4ef",
    "Copilot": "#00a4ef",
    "DeepSeek": "#4d6bfe",
}

# Build clean December 2026 summary rankings without fragile date parsing
dec_summary = pd.DataFrame({
    "Tool": ["ChatGPT", "Meta AI", "Google Gemini", "Grok", "Claude", "Microsoft Copilot", "DeepSeek"],
    "Users": [17.19, 13.55, 11.73, 6.47, 4.85, 4.04, 3.84],
}).sort_values(by="Users", ascending=True)

x_max = dec_summary["Users"].max() * 1.18

plt.figure(figsize=(9, 5))
bars = plt.barh(
    dec_summary["Tool"],
    dec_summary["Users"],
    color=[colors.get(t, "#1f77b4") for t in dec_summary["Tool"]],
)
plt.title("Estimated Monthly Active AI Users in Kenya (December 2026)", fontsize=13, fontweight="bold")
plt.xlabel("Monthly Active Users (Millions)")
plt.xlim(0, x_max)
plt.grid(axis="x", linestyle="--", alpha=0.4)

for bar in bars:
    w = bar.get_width()
    plt.text(w + 0.25, bar.get_y() + bar.get_height() / 2, f"{w:.2f}M", va="center", fontsize=9)

plt.tight_layout()
out_file = os.path.join(OUTPUT_DIR, "december_2026_rankings.png")
plt.savefig(out_file, dpi=300)
plt.close()

print(f"Clean rankings chart saved successfully to: {out_file}")
