# Frozen trend scorecard hub. exec'd from build.py after extras.
import json as _json
_SC = _json.load(open("trend-scorecard/scorecard.json"))
_SUM = _SC["summary"]
_ROWS = _SC["rows"]

def _n(v):
    if v is None:
        return "—"
    if isinstance(v, float):
        return f"{v:.1f}"
    return f"{v:,}" if isinstance(v, int) else str(v)

def _row_html(r):
    art = r.get("wikipedia_article") or "—"
    wiki = r.get("wikipedia_url")
    pv = r.get("pageviews_url")
    art_html = f'<a href="{wiki}" rel="noopener" target="_blank">{esc(art)}</a>' if wiki else "—"
    check = f'<a href="{pv}" rel="noopener" target="_blank">Pageviews</a>' if pv else "—"
    reason = r.get("unmatched_reason") or ""
    result = r["result"]
    peak = r.get("peak_date") or "—"
    lead = "—" if r.get("lead_days") is None else str(r["lead_days"])
    return (
        f'<tr data-result="{esc(result)}" data-cat="{esc(r["category"])}">'
        f'<td>{esc(r["published"])}</td>'
        f'<td>{esc(r["title"])}<br><span class="src">{esc(r["category"])} · {esc(r["when_label"])}</span></td>'
        f'<td>{art_html}<br><span class="src">{esc(r["match_scope"])}</span></td>'
        f'<td>{esc(result)}</td>'
        f'<td>{esc(peak)}</td>'
        f'<td data-v="{r["peak_views"] if r.get("peak_views") is not None else ""}">{_n(r.get("peak_views"))}</td>'
        f'<td data-v="{r["lead_days"] if r.get("lead_days") is not None else ""}">{esc(lead)}</td>'
        f'<td>{check}{("<br><span class=src>"+esc(reason)+"</span>") if reason else ""}</td>'
        f'</tr>'
    )

_hits = [r for r in _ROWS if r["result"] == "hit"]
_miss = [r for r in _ROWS if r["result"] == "miss"]
_un = [r for r in _ROWS if r["result"] == "unmatched"]
_hit_rate = _SUM["hit_rate_among_matched"]
_hit_pct = f"{_hit_rate*100:.1f}%" if _hit_rate is not None else "—"

_SC_HTML = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> &gt; <span>Trend scorecard</span></nav>
<p class="archive-note"><strong>Reference hub, checked {_SUM["checked"]}.</strong> This page scores a frozen set of trend cards from the Trends Incoming archive. It is not a live trend feed. The card desk was last curated on {_SUM["archive_freeze_label"]}.</p>
<h1>Trend scorecard: frozen archive calls</h1>
<p>This is the public record of {_SUM["cards"]} trend cards that were on the homepage archive. Each card is a call we published. Later, we looked up daily English Wikipedia pageviews for a matching article and marked whether the card went up on or before the peak day in a fixed window. Hits and misses are both listed. Cards with no close Wikipedia match stay unmatched. No figure on this page is estimated.</p>
<div class="scgrid">
<div class="card"><h2>Cards frozen</h2><p class="tdprice"><b>{_SUM["cards"]}</b></p><p>Homepage archive calls, last curated {_SUM["archive_freeze_label"]}.</p></div>
<div class="card"><h2>Hits</h2><p class="tdprice"><b>{_SUM["hits"]}</b></p><p>Published on or before the Wikipedia pageview peak in the window.</p></div>
<div class="card"><h2>Misses</h2><p class="tdprice"><b>{_SUM["misses"]}</b></p><p>Published after that peak day.</p></div>
<div class="card"><h2>Unmatched</h2><p class="tdprice"><b>{_SUM["unmatched"]}</b></p><p>No close English Wikipedia article, so no score.</p></div>
</div>
<p>Among the {_SUM["matched"]} matched cards, {_SUM["hits"]} were hits ({_hit_pct}). The median lead time on matched cards was {_SUM["median_lead_days_among_matched"]} days. A positive lead means the card went up before the peak. A negative lead means it went up after.</p>
<p><a class="tdbtn" href="trend-scorecard.csv">Download the scorecard CSV</a> · <a href="#method">Read the methodology</a> · <a href="../trend-data/">Trend Data packages</a></p>

<h2 id="window">Peak window</h2>
<p>The peak window is <b>{_SUM["window_start"]} through {_SUM["window_end"]}</b>, inclusive. {_SUM["window_end"]} is the last complete UTC day before this check. For each matched article, the peak day is the day with the highest user pageviews in that window. If two days tie, the earlier day wins.</p>
<p>A <b>hit</b> means the published date is on or before the peak day. A <b>miss</b> means the published date is after the peak day. We do not drop misses to make the record look better.</p>

<h2 id="published">How published dates were frozen</h2>
<p>If a card has a guide or explainer, the published date is the earlier first-publish date of those pages in the site date log, unless that date is after 3 November 2026. Later evergreen rewrites are ignored. Cards with no dedicated page are dated {_SUM["archive_freeze"]}, the last card-desk freeze. That rule is conservative. A card that was on the site earlier can still score as a miss when we cannot document an earlier publish date.</p>

<h2 id="hits">Hits ({len(_hits)})</h2>
<p>These matched cards went up on or before the pageview peak.</p>
<div class="scwrap"><table class="sortable" id="hits-table"><thead><tr><th>Published</th><th>Card</th><th>Wikipedia article</th><th>Result</th><th>Peak day</th><th>Peak views</th><th>Lead days</th><th>Check</th></tr></thead><tbody>
{"".join(_row_html(r) for r in _hits)}
</tbody></table></div>

<h2 id="misses">Misses ({len(_miss)})</h2>
<p>These matched cards went up after the pageview peak. They stay on the record.</p>
<div class="scwrap"><table class="sortable" id="misses-table"><thead><tr><th>Published</th><th>Card</th><th>Wikipedia article</th><th>Result</th><th>Peak day</th><th>Peak views</th><th>Lead days</th><th>Check</th></tr></thead><tbody>
{"".join(_row_html(r) for r in _miss)}
</tbody></table></div>

<h2 id="unmatched">Unmatched cases ({len(_un)})</h2>
<p>These cards stay in the archive, but they are not scored. A miss needs a matching article. We do not borrow a country, city, or parent topic page just to force a number.</p>
<div class="scwrap"><table class="sortable" id="unmatched-table"><thead><tr><th>Published</th><th>Card</th><th>Wikipedia article</th><th>Result</th><th>Peak day</th><th>Peak views</th><th>Lead days</th><th>Why unmatched</th></tr></thead><tbody>
{"".join(_row_html(r) for r in _un)}
</tbody></table></div>

<h2 id="all">Full table</h2>
<p class="by">The Hits, Misses, Unmatched and full tables are all readable without JavaScript. Optional filters, when available, apply only to the full table.</p>
<p class="scfilters" id="scfilters" hidden>
<label>Show <select id="sc-result"><option value="all">all results</option><option value="hit">hits</option><option value="miss">misses</option><option value="unmatched">unmatched</option></select></label>
<label>Category <select id="sc-cat"><option value="all">all categories</option></select></label>
</p>
<div class="scwrap"><table class="sortable" id="all-table"><thead><tr><th>Published</th><th>Card</th><th>Wikipedia article</th><th>Result</th><th>Peak day</th><th>Peak views</th><th>Lead days</th><th>Check</th></tr></thead><tbody>
{"".join(_row_html(r) for r in _ROWS)}
</tbody></table></div>

<h2 id="method">Methodology, dated {_SUM["checked"]}</h2>
<p>We use the <a href="https://wikimedia.org/api/rest_v1/metrics/pageviews/" rel="noopener" target="_blank">Wikimedia Analytics pageviews API</a>. The request is English Wikipedia, all-access, user agents, daily counts. That series is <b>Wikipedia pageview history</b>. It is not US search volume, not Google Trends, and not a count of social posts.</p>
<p>Pageviews are one public measure of attention. They miss people who never open Wikipedia, and a company or topic article can move for reasons other than the card. Where the article is a person, work, or dated event named on the card, the match is specific. Where the closest article is a broader topic or organization, the row says so. Anyone can open the Pageviews link on a row and check the same window.</p>
<p>Source note: Wikimedia Foundation, Pageviews API, retrieved {_SUM["checked"]}. Window {_SUM["window_start"]} to {_SUM["window_end"]}. Agent filter: user. Access: all-access.</p>
<p>The homepage cards themselves were last curated on {_SUM["archive_freeze_label"]}. This scorecard does not refresh those cards and does not claim they are live.</p>

<div class="card" id="cite" style="background:#fff8e6;margin:14px 0"><h2 style="margin-top:0">Cite this scorecard</h2>
<p>Trends Incoming. "Trend scorecard: frozen archive calls." Checked {_SUM["checked"]}. https://trendsincoming.com/trend-scorecard/</p>
<p class="src">Pageview figures come from Wikimedia Analytics. Free to reuse with a link back. Not financial advice.</p>
<p><a href="trend-scorecard.csv">Download CSV</a></p></div>
<style>
.scgrid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:14px 0}}
.scwrap{{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:10px 0 18px}}
.scwrap table{{min-width:720px}}
.scfilters{{display:flex;flex-wrap:wrap;gap:12px;margin:8px 0}}
.tdbtn{{display:inline-block;font-weight:700;padding:8px 14px;border:2px solid var(--ink);border-radius:8px;background:var(--pink);color:#fff;text-decoration:none}}
</style>
<script>
(function(){{
  var box=document.getElementById("scfilters"); if(!box) return; box.hidden=false;
  var table=document.getElementById("all-table"); if(!table) return;
  var cat=document.getElementById("sc-cat"), res=document.getElementById("sc-result");
  var seen={{}};
  [].forEach.call(table.tBodies[0].rows, function(r){{ var c=r.getAttribute("data-cat"); if(c && !seen[c]){{ seen[c]=1; var o=document.createElement("option"); o.value=c; o.textContent=c; cat.appendChild(o); }} }});
  function apply(){{
    var rv=res.value, cv=cat.value;
    [].forEach.call(table.tBodies[0].rows, function(r){{
      var okR=rv==="all"||r.getAttribute("data-result")===rv;
      var okC=cv==="all"||r.getAttribute("data-cat")===cv;
      r.hidden=!(okR&&okC);
    }});
  }}
  res.addEventListener("change", apply); cat.addEventListener("change", apply);
}})();
</script>
'''

_SC_LD = [
    {"@context": "https://schema.org", "@type": "Dataset", "name": "Trends Incoming frozen trend scorecard",
     "description": "Frozen homepage archive cards scored against English Wikipedia pageview history. Pageviews are not US search volume.",
     "url": B + "/trend-scorecard/", "creator": {"@type": "Organization", "name": "The Trends Incoming team", "url": B + "/about/"},
     "dateModified": _SUM["checked"], "temporalCoverage": _SUM["window_start"] + "/" + _SUM["window_end"],
     "isAccessibleForFree": True,
     "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": B + "/trend-scorecard/trend-scorecard.csv"}]},
    {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": "Trend scorecard", "item": B + "/trend-scorecard/"}]},
]
page("trend-scorecard/index.html",
     "Trend scorecard: frozen archive calls and Wikipedia pageviews",
     "Frozen Trends Incoming archive cards scored against Wikimedia pageview history, with hits, misses, unmatched cases, methodology and a CSV download.",
     _SC_HTML, ld=_SC_LD, article=False, rel=False)
