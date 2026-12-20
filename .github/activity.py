"""Generate the profile's activity chart. Run from the repository root."""
import json
import os
import re
import subprocess
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""


def contributions(login):
    response = subprocess.check_output([
        "gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={login}"
    ])
    result = json.loads(response)
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    calendar = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {date.fromisoformat(d["date"]): int(d["contributionCount"])
            for week in calendar["weeks"] for d in week["contributionDays"]}


def full_weeks(days, today):
    # Exclude the current week. A missing day should fail the run, not show as zero.
    start = today - timedelta(days=today.weekday() + 84)
    weeks = []
    for i in range(12):
        monday = start + timedelta(weeks=i)
        total = sum(days[monday + timedelta(days=j)] for j in range(7))
        weeks.append((monday, total))
    return weeks


def chart(weeks):
    start, end = weeks[0][0], weeks[-1][0] + timedelta(days=6)
    peak = max(1, max(value for _, value in weeks))
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="864" height="254"
 viewBox="0 0 864 254" font-family="DejaVu Sans Mono,monospace" fill="#edf2fa">
<title>Contributions GitHub · {start} – {end}</title>
<desc>12 weeks, Monday to Sunday. {sum(v for _, v in weeks)} contributions.</desc>
<rect width="864" height="254" rx="14" fill="#101722"/>
<rect x="16" y="14" width="832" height="40" rx="8" fill="#172130"/>
<circle cx="37" cy="34" r="5" fill="#8bd5e6"/>
<text x="54" y="40" font-size="17">git / contributions</text>
<text x="828" y="40" text-anchor="end" font-size="16" fill="#bac6d7">{start:%d.%m.%Y} – {end:%d.%m.%Y}</text>
<path d="M24 205H840 M24 150H840 M24 95H840" stroke="#2c3849" stroke-dasharray="4 5"/>
<g text-anchor="middle">"""]
    for i, (monday, value) in enumerate(weeks):
        x = 58 + i * 68
        height = max(2, round(110 * value / peak)) if value else 0
        color = "#8bd5e6" if i == 11 else "#5689a5"
        size = min(17, 81 // len(str(value)))
        parts.append(f"""<g>
<rect x="{x-20}" y="{205-height}" width="40" height="{height}" rx="4" fill="{color}"/>
<text x="{x}" y="{195-height}" font-size="{size}">{value}</text>
<text x="{x}" y="232" font-size="15" fill="#bac6d7">{monday:%d/%m}</text>
</g>""")
    return "\n".join(parts + ["</g></svg>\n"])


def publish(svg):
    readme = Path("README.md")
    text = readme.read_text(encoding="utf-8")
    # Only migrate the original external calendar. Leave custom URLs untouched.
    updated = re.sub(r"^\[activity-chart\]: https://ghchart\.rshah\.org/11667e/[\w-]+$",
                     "[activity-chart]: ./assets/activity.svg", text, flags=re.MULTILINE)
    output = Path("assets/activity.svg")
    output.parent.mkdir(exist_ok=True)
    output.write_text(svg, encoding="utf-8")
    if updated != text:
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    data = contributions(os.environ["GITHUB_REPOSITORY_OWNER"])
    publish(chart(full_weeks(data, datetime.now(timezone.utc).date())))
