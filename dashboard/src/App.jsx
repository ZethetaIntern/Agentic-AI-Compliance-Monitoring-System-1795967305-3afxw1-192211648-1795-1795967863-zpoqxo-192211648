import { useCallback, useEffect, useMemo, useState } from "react";
import "./App.css";

const API = (import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1").replace(/\/$/, "");
const nav = ["Overview", "Cases", "Investigation", "Agents", "Orchestration", "Scenarios", "Review queue", "Reports", "Regulatory sources", "Settings"];
const agentName = { TM: "Transaction Monitor", CS: "Communication Scanner", RU: "Regulatory Update Tracker", RG: "Report Generator" };
async function request(path, options = {}) {
  const token = sessionStorage.getItem("complianceApiToken");
  const auth = token ? { Authorization: `Bearer ${token}` } : {};
  const response = await fetch(`${API}${path}`, { headers: { "Content-Type": "application/json", ...auth, ...options.headers }, ...options });
  if (!response.ok) { const body = await response.json().catch(() => ({})); throw new Error(body.detail || `Request failed (${response.status})`); }
  return response.json();
}
function fmt(value) { return value ? new Date(value).toLocaleString() : "—"; }
function Badge({ children }) { return <span className={`badge ${String(children).toLowerCase().replaceAll("_", "-")}`}>{String(children || "UNKNOWN").replaceAll("_", " ")}</span>; }
function Empty({ title, detail }) { return <div className="empty"><span>◇</span><strong>{title}</strong><p>{detail}</p></div>; }

export default function App() {
  const [page, setPage] = useState("Overview");
  const [summary, setSummary] = useState(null);
  const [cases, setCases] = useState([]);
  const [agents, setAgents] = useState([]);
  const [scenarios, setScenarios] = useState([]);
  const [reports, setReports] = useState([]);
  const [sources, setSources] = useState({ configured_sources: [], case_evidence: [] });
  const [settings, setSettings] = useState(null);
  const [selectedId, setSelectedId] = useState("");
  const [detail, setDetail] = useState(null);
  const [events, setEvents] = useState([]);
  const [activity, setActivity] = useState([]);
  const [providerStatus, setProviderStatus] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [search, setSearch] = useState("");
  const [statusFilter, setStatusFilter] = useState("");
  const [priorityFilter, setPriorityFilter] = useState("");
  const [casePage, setCasePage] = useState(0);
  const [notice, setNotice] = useState("");
  const [tokenDraft, setTokenDraft] = useState("");
  const [tokenSet, setTokenSet] = useState(Boolean(sessionStorage.getItem("complianceApiToken")));

  function saveApiToken(event) {
    event.preventDefault();
    sessionStorage.setItem("complianceApiToken", tokenDraft);
    setTokenSet(Boolean(tokenDraft));
    setTokenDraft("");
    refresh();
  }
  function clearApiToken() {
    sessionStorage.removeItem("complianceApiToken");
    setTokenSet(false);
    setSummary(null);
    setCases([]);
    setDetail(null);
    setEvents([]);
    setReports([]);
  }

  const refresh = useCallback(async () => {
    setError("");
    try {
      const [s, c, a, sc, r, src, cfg] = await Promise.all([
        request("/dashboard/summary"), request("/cases?limit=100"), request("/agents"), request("/scenarios"), request("/reports"), request("/sources"), request("/settings/status"),
      ]);
      setSummary(s); setCases(c.items); setAgents(a); setScenarios(sc); setReports(r); setSources(src); setSettings(cfg);
      if (!selectedId && c.items.length) setSelectedId(c.items[0].id);
    } catch (e) { setError(e.message); }
  }, [selectedId]);

  const loadDetail = useCallback(async (id) => {
    if (!id) return;
    try {
      const [d, ev] = await Promise.all([request(`/cases/${id}`), request(`/cases/${id}/events`)]);
      setDetail(d); setEvents(ev);
    } catch (e) { setError(e.message); }
  }, []);
  useEffect(() => { const timer = window.setTimeout(() => { refresh(); }, 0); return () => window.clearTimeout(timer); }, [refresh]);
  useEffect(() => { if (!selectedId) return undefined; const timer = window.setTimeout(() => { loadDetail(selectedId); }, 0); return () => window.clearTimeout(timer); }, [selectedId, loadDetail]);

  async function act(fn, message, resolveDetailId = (result) => result?.case_id || selectedId) {
    setBusy(true); setNotice(""); setError("");
    try {
      const result = await fn();
      const nextDetailId = resolveDetailId(result);
      await refresh();
      if (nextDetailId) { setSelectedId(nextDetailId); await loadDetail(nextDetailId); }
      setNotice(typeof message === "function" ? message(result) : message);
    }
    catch (e) { setError(e.message); }
    finally { setBusy(false); }
  }
  async function createCase() {
    const title = window.prompt("Case title"); if (!title) return;
    const description = window.prompt("Short case description", "") || "";
    await act(async () => { const created = await request("/cases", { method: "POST", body: JSON.stringify({ title, description }) }); setPage("Investigation"); return created; }, "Case created.", (created) => created.id);
  }
  async function addEvidence() {
    if (!detail) return;
    const kind = window.prompt("Evidence type: TRANSACTION, COMMUNICATION, REGULATORY, OTHER", "TRANSACTION"); if (!kind) return;
    const text = window.prompt("Evidence summary (do not paste secrets or unnecessary personal data)"); if (!text) return;
    const provenance = { submitted_by_user: true };
    await act(() => request(`/cases/${detail.id}/evidence`, { method: "POST", body: JSON.stringify({ kind: kind.toUpperCase(), summary: text, source: "User submission", provenance }) }), "Evidence added.");
  }
  async function importCsv(event) {
    const file = event.target.files?.[0]; event.target.value = "";
    if (!file || !detail) return;
    const kind = window.prompt("Import type: transactions or communications", "transactions"); if (!kind) return;
    await act(async () => {
      const body = new FormData(); body.append("file", file);
      const token = sessionStorage.getItem("complianceApiToken");
      const response = await fetch(`${API}/imports/${kind.toLowerCase()}?case_id=${encodeURIComponent(detail.id)}`, { method: "POST", body, headers: token ? { Authorization: `Bearer ${token}` } : {} });
      const data = await response.json(); if (!response.ok) throw new Error(data.detail || `Import failed (${response.status})`);
      setNotice(`CSV imported: ${data.valid_rows} valid rows, ${data.invalid_rows.length} retained invalid rows.`);
    }, "CSV import completed.");
  }
  async function runAnalysis() {
    if (!detail) return;
    await act(async () => { const result = await request(`/cases/${detail.id}/analyze`, { method: "POST" }); setNotice(`Analysis completed: ${result.findings.length} agents responded.`); }, "Analysis complete.");
  }
  async function registerSource() {
    const name = window.prompt("Source name"); if (!name) return;
    const url = window.prompt("HTTPS source URL (host must be configured in REGULATORY_ALLOWED_DOMAINS)"); if (!url) return;
    await act(() => request("/sources", { method: "POST", body: JSON.stringify({ name, url }) }), "Regulatory source registered.");
  }
  async function checkSource(id) {
    await act(() => request(`/sources/${id}/check${selectedId ? `?case_id=${encodeURIComponent(selectedId)}` : ""}`, { method: "POST" }), "Source check completed. Review the recorded status.");
  }
  async function runScenario(id) {
    await act(async () => { const result = await request(`/scenarios/${id}/execute`, { method: "POST" }); setPage("Investigation"); return result; }, (result) => `${id} executed as synthetic demo data. ${result.note}`, (result) => result.case_id);
  }
  async function submitReview(event) {
    event.preventDefault(); const form = new FormData(event.currentTarget);
    await act(() => request(`/cases/${detail.id}/review`, { method: "POST", body: JSON.stringify({ reviewer: form.get("reviewer"), decision: form.get("decision"), notes: form.get("notes") }) }), "Review decision saved.");
  }
  const filtered = useMemo(() => cases.filter(c => `${c.title} ${c.id} ${c.status} ${c.priority}`.toLowerCase().includes(search.toLowerCase()) && (!statusFilter || c.status === statusFilter) && (!priorityFilter || c.priority === priorityFilter)).sort((a, b) => new Date(b.updated_at) - new Date(a.updated_at)), [cases, search, statusFilter, priorityFilter]);
  const pageSize = 20;
  async function agentHistory(id) { const rows = await request(`/agents/${id}/activity`); setActivity(rows); setPage("Orchestration"); }
  async function checkProvider() {
    setBusy(true); setError(""); setNotice("");
    try {
      const result = await request("/settings/provider-check", { method: "POST" });
      setProviderStatus(result);
      setNotice(result.available ? `Gemini connectivity verified for ${result.model}.` : `Gemini status: ${result.status}.`);
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  }

  return <div className="shell">
    <aside className="sidebar"><a className="brand" href="#overview" onClick={(e) => { e.preventDefault(); setPage("Overview"); }}><span className="brand-mark">C</span><span><b>COMPLIANCE</b><small>MONITORING SYSTEM</small></span></a>
      <div className="nav-label">WORKSPACE</div><nav>{nav.map(item => <button key={item} className={page === item ? "nav-link selected" : "nav-link"} onClick={() => setPage(item)}><span className="nav-glyph">{({Overview:"▦",Cases:"▤",Investigation:"⌕",Agents:"◇",Orchestration:"⇄",Scenarios:"▧", "Review queue":"☷",Reports:"▥", "Regulatory sources":"§",Settings:"⚙"})[item]}</span>{item}{item === "Review queue" && summary?.awaiting_review > 0 && <i>{summary.awaiting_review}</i>}</button>)}</nav>
      <div className="sidebar-foot"><span className={`health-dot ${error ? "bad" : ""}`} />{error ? "API unavailable" : "Connected workspace"}<small>Prototype · {settings?.demo_mode ? "Synthetic demo mode" : "Demo mode off"}</small></div>
    </aside>
    <main className="main"><header className="topbar"><div><span className="crumb">OPERATIONS /</span><b>{page.toUpperCase()}</b></div><div className="top-actions"><form onSubmit={saveApiToken} className="api-token-form"><input aria-label="API access token" type="password" autoComplete="off" placeholder={tokenSet ? "API token active for this tab" : "Enter API access token"} value={tokenDraft} onChange={(event) => setTokenDraft(event.target.value)} /><button className="button secondary small" type="submit" disabled={!tokenDraft}>Connect</button>{tokenSet && <button className="button secondary small" type="button" onClick={clearApiToken}>Disconnect</button>}</form><span className="env-pill">WORKSPACE</span><button className="button secondary small" onClick={refresh}>Refresh</button><span className="user-badge">OP</span></div></header>
      <section className="content">
        {error && <div className="alert error" role="alert"><b>Could not load application data</b><span>{error}</span><button onClick={refresh}>Retry</button></div>}
        {notice && <div className="alert success" role="status">{notice}<button onClick={() => setNotice("")}>Dismiss</button></div>}
        {page === "Overview" && <><PageTitle eyebrow="COMPLIANCE OPERATIONS" title="Overview" desc="Current case workload and system activity from the local application database." actions={<button className="button primary" onClick={createCase}>＋ Create case</button>} />
          {summary && <><div className="metric-grid">{[["Total cases", summary.total_cases, "Across all statuses"],["Open investigations", summary.open_cases, "Active case records"],["Awaiting review", summary.awaiting_review, "Human action required"],["Escalated", summary.escalated, "Priority P1 or P2"]].map(([label, value, note]) => <div className="metric" key={label}><span>{label}</span><strong>{value}</strong><small>{note}</small></div>)}</div>
          <div className="two-col"><Panel title="Recent cases" action={<button className="text-btn" onClick={() => setPage("Cases")}>View all →</button>}>{summary.recent_cases.length ? <CaseTable rows={summary.recent_cases} select={(id) => { setSelectedId(id); setPage("Investigation"); }} compact /> : <Empty title="No cases yet" detail="Create a case or execute one of the documented scenarios." />}</Panel>
            <Panel title="Priority distribution"><div className="distribution">{Object.entries(summary.risk_distribution).length ? Object.entries(summary.risk_distribution).map(([key, count]) => <div key={key}><div><Badge>{key}</Badge><b>{count}</b></div><div className="bar"><i style={{ width: `${Math.max(4, count / Math.max(1, summary.total_cases) * 100)}%` }} /></div></div>) : <Empty title="No priority data" detail="Priority counts appear after cases are created and analyzed." />}</div></Panel></div>
          <div className="two-col"><Panel title="Case intake · last 7 days"><div className="trend-chart">{summary.case_trend.map(day => <div className="trend-column" key={day.date}><b>{day.count}</b><i style={{ height: `${Math.max(3, day.count / Math.max(1, ...summary.case_trend.map(x => x.count)) * 100)}%` }} /><small>{day.date.slice(5)}</small></div>)}</div></Panel><Panel title="Coverage and platform health"><div className="coverage-list"><div><span>Cases without evidence</span><b>{summary.cases_without_evidence}</b></div><div><span>Unavailable agent runs</span><b>{summary.unavailable_agent_runs}</b></div><div><span>Open human escalations</span><b>{summary.open_escalations}</b></div><div><span>Backend / database</span><b>{settings?.backend || "Checking"} / {settings?.database || "Checking"}</b></div><div><span>Gemini</span><b>{settings?.llm_configured ? `Configured · ${settings.model}` : "Not configured"}</b></div></div></Panel></div>
          <Panel title="Agent readiness"><div className="agent-strip">{agents.map(a => <button key={a.id} className="agent-mini" onClick={() => agentHistory(a.id)}><span className="agent-avatar">{a.id}</span><span><b>{a.name}</b><small>{a.last_execution ? `Last run ${fmt(a.last_execution)}` : "No execution recorded"}</small></span><Badge>{a.status}</Badge></button>)}</div></Panel>
          <p className="data-note">{summary.demo_data_present ? "DEMO DATA is present. Synthetic examples are labeled and must not be treated as real incidents." : "No synthetic demo cases are present."}</p></>}</>}

        {page === "Cases" && <><PageTitle eyebrow="INVESTIGATION MANAGEMENT" title="Cases" desc="Search, filter, sort and page through persisted compliance investigations." actions={<button className="button primary" onClick={createCase}>＋ Create case</button>} /><div className="toolbar"><input value={search} onChange={e => { setSearch(e.target.value); setCasePage(0); }} placeholder="Search cases, status or priority" aria-label="Search cases"/><select aria-label="Filter by status" value={statusFilter} onChange={e => { setStatusFilter(e.target.value); setCasePage(0); }}><option value="">All statuses</option>{["OPEN","AWAITING_REVIEW","REVIEW_REQUIRED","INVESTIGATING","ESCALATED","ANALYZED","CLOSED"].map(x => <option key={x} value={x}>{x.replaceAll("_", " ")}</option>)}</select><select aria-label="Filter by priority" value={priorityFilter} onChange={e => { setPriorityFilter(e.target.value); setCasePage(0); }}><option value="">All priorities</option>{["P1_CRITICAL","P2_HIGH","P3_MEDIUM","P4_LOW","P5_INFORMATIONAL"].map(x => <option key={x} value={x}>{x.replaceAll("_", " ")}</option>)}</select><span>{filtered.length} cases</span></div><CaseTable rows={filtered.slice(casePage * pageSize, (casePage + 1) * pageSize)} select={id => { setSelectedId(id); setPage("Investigation"); }} /><div className="pagination"><button className="button secondary" disabled={casePage === 0} onClick={() => setCasePage(casePage - 1)}>Previous</button><span>Page {casePage + 1} of {Math.max(1, Math.ceil(filtered.length / pageSize))}</span><button className="button secondary" disabled={(casePage + 1) * pageSize >= filtered.length} onClick={() => setCasePage(casePage + 1)}>Next</button></div></>}

        {page === "Investigation" && <><PageTitle eyebrow="CASE WORKSPACE" title={detail?.title || "Select an investigation"} desc={detail ? `Case ${detail.id} · Correlation ${detail.correlation_id}` : "Choose a case from the Cases page."} actions={detail && <><button className="button secondary" onClick={addEvidence}>＋ Add evidence</button><button className="button primary" disabled={busy} onClick={runAnalysis}>{busy ? "Analyzing…" : "Run analysis"}</button></>} />
          {detail ? <><div className="case-banner"><div><Badge>{detail.status}</Badge> <Badge>{detail.priority}</Badge>{detail.demo && <span className="demo-tag">DEMO DATA</span>}<p>{detail.description || "No description supplied."}</p></div><div className="score"><strong>{detail.risk_score}</strong><small>Risk triage</small><strong>{detail.confidence}</strong><small>Evidence support</small></div></div>
          <div className="case-tools"><span>Attach evidence from an authorized source or import CSV records.</span><label className="button secondary file-button">Import CSV<input type="file" accept=".csv,text/csv" onChange={importCsv} /></label></div>
          <div className="two-col"><Panel title={`Agent findings (${detail.findings.length})`}>{detail.findings.length ? <div className="finding-list">{detail.findings.map(f => <article className="finding" key={f.id}><div className="finding-head"><b><span className="agent-avatar small-avatar">{f.agent_id}</span>{agentName[f.agent_id]}</b><Badge>{f.status}</Badge></div><p>{f.summary}</p><small>{f.explanation}</small><div className="finding-meta">Evidence confidence {f.confidence} · Risk {f.risk_score} · {f.duration_ms} ms {f.model && `· ${f.model}`}</div>{f.uncertainty.length > 0 && <div className="muted">Uncertainty: {f.uncertainty.join(", ")}</div>}</article>)}</div> : <Empty title="Analysis has not run" detail="Add evidence and run the coordinated agent workflow." />}</Panel>
          <Panel title={`Evidence (${detail.evidence.length})`}>{detail.evidence.length ? detail.evidence.map(e => <div className="evidence-row" key={e.id}><Badge>{e.kind}</Badge><div><b>{e.source}</b><p>{e.summary}</p><small>{e.id} · {fmt(e.created_at)} {e.demo && "· DEMO DATA"}</small></div></div>) : <Empty title="No evidence attached" detail="Add transaction, communication or regulatory evidence to begin." />}</Panel></div>
          <div className="two-col"><Panel title="Human review"><form className="review-form" onSubmit={submitReview}><label>Reviewer name (not authenticated)<input name="reviewer" required placeholder="Free-text audit label" /></label><label>Decision<select name="decision"><option value="ACKNOWLEDGED">Acknowledge</option><option value="NEEDS_MORE_EVIDENCE">Request more evidence</option><option value="ESCALATED">Escalate</option><option value="CLOSED">Close case</option></select></label><label className="wide">Review notes<textarea name="notes" rows="3" placeholder="Record rationale and next steps" /></label><button className="button primary" disabled={busy}>Save review decision</button></form>{detail.reviews.map(r => <div className="review-history" key={r.id}><b>{r.reviewer}</b> · {r.decision}<small>{fmt(r.created_at)} · {r.notes}</small></div>)}</Panel>
          <Panel title="Case activity timeline">{events.length ? <ol className="timeline">{events.map(ev => <li key={ev.id}><i /><b>{ev.event_type.replaceAll(".", " ")}</b><small>{fmt(ev.created_at)} · {ev.actor}</small><code>{JSON.stringify(ev.details)}</code></li>)}</ol> : <Empty title="No events" detail="Case lifecycle actions appear here." />}</Panel></div>
          <Panel title="Reports"><ReportList items={reports.filter(r => r.case_id === detail.id)} /></Panel></> : <Empty title="No case selected" detail="Open a case from the Cases page." />}</>}

        {page === "Agents" && <><PageTitle eyebrow="SPECIALIZED ANALYSIS" title="AI agents" desc="Four bounded workers. Execution state and results are read from persisted agent findings." /> <div className="agent-cards">{agents.map(a => <article className="agent-card" key={a.id}><div className="agent-card-top"><span className="agent-avatar">{a.id}</span><Badge>{a.status}</Badge></div><h2>{a.name}</h2><p>{({TM:"Reviews transaction, order and payment evidence for configured indicators.",CS:"Scans authorized communication evidence while preserving context and uncertainty.",RU:"Tracks case-linked source records; it reports unavailable coverage when none is configured.",RG:"Creates evidence-linked reports from the coordinator's case snapshot."})[a.id]}</p><div className="agent-stat"><small>Last execution</small><b>{fmt(a.last_execution)}</b></div><div className="agent-stat"><small>Last outcome</small><Badge>{a.last_result || "NOT RUN"}</Badge></div><button className="button secondary" onClick={() => agentHistory(a.id)}>View execution history</button></article>)}</div></>}

        {page === "Orchestration" && <><PageTitle eyebrow="COORDINATION TRACE" title="Agent activity" desc="Persisted execution events show which agents ran, their outcomes, duration and evidence references." />{activity.length ? <div className="table-wrap"><table><thead><tr><th>Agent</th><th>Case</th><th>Outcome</th><th>Finding</th><th>Duration</th><th>Model</th><th>Time</th></tr></thead><tbody>{activity.map(a => <tr key={a.id}><td><b>{a.agent_id}</b></td><td><button className="link-btn" onClick={() => { setSelectedId(a.case_id); setPage("Investigation"); }}>{a.case_id.slice(0, 8)}</button></td><td><Badge>{a.status}</Badge></td><td>{a.summary}</td><td>{a.duration_ms} ms</td><td>{a.model || "Deterministic rules"}</td><td>{fmt(a.created_at)}</td></tr>)}</tbody></table></div> : <Empty title="No execution history" detail="Run analysis on a case to record orchestration events." />}</>}

        {page === "Scenarios" && <><PageTitle eyebrow="DOCUMENTED FIXTURES" title="Scenario library" desc="Original CS-01 through CS-20 documents remain the source. Execution creates a separate, clearly labeled synthetic case." /><div className="scenario-grid">{scenarios.map(s => <article className="scenario-item" key={s.id}><div><b>{s.id}</b><Badge>{s.automated_test ? "AUTOMATED TEST" : "DOCUMENTATION"}</Badge></div><p>{s.title.replace(/^#\s*/, "")}</p><button className="button secondary" disabled={busy} onClick={() => runScenario(s.id)}>Execute synthetic fixture</button></article>)}</div><p className="data-note">Executing scenario text is not a reproduction of the documented trace, a test result, or a legal finding.</p></>}

        {page === "Review queue" && <><PageTitle eyebrow="HUMAN OVERSIGHT" title="Review queue" desc="Cases awaiting an authenticated human decision. Reviewer identity is recorded as entered." /><CaseTable rows={cases.filter(c => ["AWAITING_REVIEW", "ESCALATED", "INVESTIGATING"].includes(c.status))} select={id => { setSelectedId(id); setPage("Investigation"); }} /></>}
        {page === "Reports" && <><PageTitle eyebrow="CASE OUTPUTS" title="Reports" desc="Generated reports use a frozen case snapshot and remain decision support for authorized review."/><ReportList items={reports} /></>}
        {page === "Regulatory sources" && <><PageTitle eyebrow="SOURCE PROVENANCE" title="Regulatory sources" desc="HTTPS retrieval is limited to hosts explicitly configured in REGULATORY_ALLOWED_DOMAINS." actions={<button className="button primary" onClick={registerSource}>＋ Add source</button>} /><div className="source-note">RU does not invent updates. Retrieval checks content hashes and stores versions. Publication dates are left unknown unless validated; legal applicability remains a human decision.</div>{sources.configured_sources.length ? sources.configured_sources.map(s => <article className="source-item" key={s.id}><Badge>{s.status}</Badge><h3>{s.name}</h3><p><a className="link-btn" href={s.url} target="_blank" rel="noreferrer">{s.url}</a></p><small>{s.hostname} · Last checked {fmt(s.last_checked_at)} {s.last_error && `· ${s.last_error}`}</small><div><button className="button secondary" onClick={() => checkSource(s.id)}>Check source{selectedId ? " and attach to selected case" : ""}</button></div></article>) : <Empty title="No allowlisted sources configured" detail="Set REGULATORY_ALLOWED_DOMAINS in backend/.env, then register an HTTPS source from that exact host." />}{sources.case_evidence.length > 0 && <Panel title="Case-linked source evidence">{sources.case_evidence.map(s => <article className="source-item" key={s.id}><Badge>{s.status}</Badge><h3>{s.source}</h3><p>{s.summary}</p><small>{fmt(s.retrieved_at)} · {s.id}</small></article>)}</Panel>}</>}
        {page === "Settings" && <><PageTitle eyebrow="APPLICATION STATUS" title="System settings" desc="Configuration status from backend health checks. Secrets are never returned." actions={<button className="button secondary" onClick={checkProvider} disabled={busy}>Check Gemini connectivity</button>}/>{settings && <div className="settings-grid">{[["Backend API",settings.backend],["Database",settings.database],["LLM provider",settings.llm_provider],["Gemini configured",settings.llm_configured ? "YES" : "NO — API KEY REQUIRED"],["Provider availability",providerStatus?.status || settings.llm_availability],["Model",settings.model || "Not active"],["Demo mode",settings.demo_mode ? "Enabled" : "Disabled"],["CSV upload limit",`${settings.upload_limit_mb} MB`]].map(([k,v]) => <div className="setting-row" key={k}><span>{k}</span><b>{String(v)}</b></div>)}</div>}<div className="source-note">{settings?.security_note}<br/>The connectivity check sends a fixed health prompt only; it does not send case data. For Gemini setup, create backend/.env from backend/.env.example and set GEMINI_API_KEY. The key remains server-side.</div></>}
      </section>
    </main>
  </div>;
}

function PageTitle({ eyebrow, title, desc, actions }) { return <div className="page-title"><div><span className="eyebrow">{eyebrow}</span><h1>{title}</h1><p>{desc}</p></div><div>{actions}</div></div>; }
function Panel({ title, action, children }) { return <section className="panel"><header><h2>{title}</h2>{action}</header>{children}</section>; }
function CaseTable({ rows, select, compact = false }) { return rows.length ? <div className="table-wrap"><table><thead><tr><th>Case</th><th>Status</th><th>Priority</th><th>Risk</th><th>Confidence</th>{!compact && <th>Evidence</th>}<th>Updated</th></tr></thead><tbody>{rows.map(c => <tr key={c.id}><td><button className="case-link" onClick={() => select(c.id)}><b>{c.title}</b><small>{c.id.slice(0, 8)} {c.demo && "· DEMO"}</small></button></td><td><Badge>{c.status}</Badge></td><td><Badge>{c.priority}</Badge></td><td>{c.risk_score ?? "—"}</td><td>{c.confidence ?? "—"}</td>{!compact && <td>{c.evidence_count ?? "—"}</td>}<td>{fmt(c.updated_at)}</td></tr>)}</tbody></table></div> : <Empty title="No matching cases" detail="Create a case or adjust your search." />; }
function ReportList({ items }) {
  async function download(id, format) {
    const token = sessionStorage.getItem("complianceApiToken");
    const response = await fetch(`${API}/reports/${id}/download?format=${format}`, { headers: token ? { Authorization: `Bearer ${token}` } : {} });
    if (!response.ok) throw new Error(`Download failed (${response.status})`);
    const objectUrl = URL.createObjectURL(await response.blob());
    const link = document.createElement("a"); link.href = objectUrl; link.download = `report-${id}.${format}`; link.click();
    URL.revokeObjectURL(objectUrl);
  }
  return items.length ? <div className="table-wrap"><table><thead><tr><th>Report</th><th>Case</th><th>Generated</th><th>Downloads</th></tr></thead><tbody>{items.map(r => <tr key={r.id}><td><b>{r.title}</b></td><td>{r.case_id.slice(0, 8)}</td><td>{fmt(r.created_at)}</td><td><button className="link-btn" onClick={() => download(r.id, "pdf")}>PDF</button> · <button className="link-btn" onClick={() => download(r.id, "csv")}>CSV</button></td></tr>)}</tbody></table></div> : <Empty title="No reports generated" detail="Reports are created when a case analysis completes." />;
}
