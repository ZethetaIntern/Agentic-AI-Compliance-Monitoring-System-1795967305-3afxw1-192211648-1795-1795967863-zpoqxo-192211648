import { useState } from "react";
import "./App.css";

const agents = [
  {
    number: "01",
    name: "Transaction Monitor",
    short: "TM",
    description: "Monitors financial transactions and identifies potentially suspicious activity.",
    color: "blue",
  },
  {
    number: "02",
    name: "Communication Scanner",
    short: "CS",
    description: "Scans communications for potential compliance concerns and suspicious patterns.",
    color: "purple",
  },
  {
    number: "03",
    name: "Regulatory Update Tracker",
    short: "RU",
    description: "Tracks regulatory updates and identifies relevant compliance changes.",
    color: "green",
  },
  {
    number: "04",
    name: "Report Generator",
    short: "RG",
    description: "Combines agent findings into structured compliance reports.",
    color: "orange",
  },
];

const scenarios = Array.from({ length: 20 }, (_, index) => ({
  id: `CS-${String(index + 1).padStart(2, "0")}`,
}));

const navigation = [
  { id: "overview", icon: "⌂", label: "Overview" },
  { id: "agents", icon: "◈", label: "AI Agents" },
  { id: "architecture", icon: "⌘", label: "Architecture" },
  { id: "scenarios", icon: "▦", label: "Scenarios" },
  { id: "escalation", icon: "⇧", label: "Escalation" },
  { id: "documentation", icon: "▤", label: "Documentation" },
];

function App() {
  const [activePage, setActivePage] = useState("overview");

  const pageTitle =
    navigation.find((item) => item.id === activePage)?.label || "Overview";

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">✦</div>
          <div>
            <h2>COMPLY<span>AI</span></h2>
            <p>INTELLIGENCE PLATFORM</p>
          </div>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <nav className="navigation">
          {navigation.map((item) => (
            <button
              key={item.id}
              className={`nav-item ${activePage === item.id ? "active" : ""}`}
              onClick={() => setActivePage(item.id)}
            >
              <span className="nav-icon">{item.icon}</span>
              {item.label}
              {activePage === item.id && <span className="active-dot" />}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="project-status">
            <span className="status-dot" />
            <div>
              <strong>Design published</strong>
              <small>GitHub repository connected</small>
            </div>
          </div>
          <a
            className="github-link"
            href="https://github.com/192211648/Agentic-AI-Compliance-Monitoring-System"
            target="_blank"
            rel="noreferrer"
          >
            ↗ View GitHub Repository
          </a>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="breadcrumb">PROJECTS / PROJECT 1B / {pageTitle.toUpperCase()}</div>
          <div className="topbar-right">
            <span className="live-indicator"><span /> DESIGN VIEW</span>
            <div className="avatar">AI</div>
          </div>
        </header>

        <div className="page-content">
          {activePage === "overview" && <Overview setActivePage={setActivePage} />}
          {activePage === "agents" && <Agents />}
          {activePage === "architecture" && <Architecture />}
          {activePage === "scenarios" && <Scenarios />}
          {activePage === "escalation" && <Escalation />}
          {activePage === "documentation" && <Documentation />}
        </div>

        <footer className="footer">
          <span>COMPLY AI · PROJECT 1B</span>
          <span>Agentic AI Multi-Agent Compliance Monitoring System</span>
        </footer>
      </main>
    </div>
  );
}

function PageHeading({ eyebrow, title, description }) {
  return (
    <div className="page-heading">
      <div>
        <div className="eyebrow">{eyebrow}</div>
        <h1>{title}</h1>
        <p>{description}</p>
      </div>
      <span className="design-badge">DOCUMENTATION PROJECT</span>
    </div>
  );
}

function Overview({ setActivePage }) {
  return (
    <>
      <PageHeading
        eyebrow="SYSTEM OVERVIEW"
        title="Compliance Intelligence"
        description="A multi-agent design for coordinated financial compliance monitoring."
      />

      <section className="welcome-banner">
        <div>
          <div className="banner-label">AGENTIC AI · PROJECT 1B</div>
          <h2>Intelligent monitoring.<br />Coordinated decisions.</h2>
          <p>
            Four specialized agents work together through a defined monitoring,
            assessment, escalation and reporting workflow.
          </p>
          <button className="primary-button" onClick={() => setActivePage("architecture")}>
            Explore architecture <span>→</span>
          </button>
        </div>
        <div className="banner-art">
          <div className="orbit orbit-one" />
          <div className="orbit orbit-two" />
          <div className="orbit-core">✦</div>
          <div className="orbit-node node-one">TM</div>
          <div className="orbit-node node-two">CS</div>
          <div className="orbit-node node-three">RU</div>
          <div className="orbit-node node-four">RG</div>
        </div>
      </section>

      <section className="stats-grid">
        <StatCard label="SPECIALIZED AGENTS" value="04" note="Coordinated roles" icon="◈" />
        <StatCard label="DOCUMENTED SCENARIOS" value="20" note="CS-01 to CS-20" icon="▦" />
        <StatCard label="DESIGN STAGES" value="07" note="Project design structure" icon="⌘" />
        <StatCard label="COMMITTED FILES" value="51" note="Published to GitHub" icon="▤" />
      </section>

      <div className="section-heading">
        <div>
          <div className="eyebrow">SPECIALIZED INTELLIGENCE</div>
          <h2>Meet the four agents</h2>
        </div>
        <button className="text-button" onClick={() => setActivePage("agents")}>
          View all agents →
        </button>
      </div>

      <section className="agent-grid">
        {agents.map((agent) => <AgentCard key={agent.short} agent={agent} />)}
      </section>

      <div className="section-heading">
        <div>
          <div className="eyebrow">COORDINATION PIPELINE</div>
          <h2>How the system works</h2>
        </div>
        <button className="text-button" onClick={() => setActivePage("architecture")}>
          Full architecture →
        </button>
      </div>

      <Workflow />
    </>
  );
}

function StatCard({ label, value, note, icon }) {
  return (
    <div className="stat-card">
      <div className="stat-top">
        <span>{label}</span>
        <span className="stat-icon">{icon}</span>
      </div>
      <strong>{value}</strong>
      <small>{note}</small>
    </div>
  );
}

function AgentCard({ agent }) {
  return (
    <article className="agent-card">
      <div className={`agent-symbol ${agent.color}`}>{agent.short}</div>
      <div className="agent-number">AGENT {agent.number}</div>
      <h3>{agent.name}</h3>
      <p>{agent.description}</p>
      <div className="agent-card-bottom">
        <span>Specialized agent</span>
        <span>↗</span>
      </div>
    </article>
  );
}

function Agents() {
  return (
    <>
      <PageHeading
        eyebrow="MULTI-AGENT SYSTEM"
        title="Specialized AI Agents"
        description="Four distinct responsibilities within one coordinated compliance-monitoring design."
      />
      <section className="agent-grid agent-grid-large">
        {agents.map((agent) => <AgentCard key={agent.short} agent={agent} />)}
      </section>
      <div className="info-panel">
        <h3>Agent collaboration</h3>
        <p>
          The agents have separate responsibilities and communicate through the
          system's defined coordination and conflict-resolution protocols.
        </p>
      </div>
    </>
  );
}

function Workflow() {
  const steps = [
    ["01", "Signal Detection", "Identify relevant signals"],
    ["02", "Agent Communication", "Share findings"],
    ["03", "Confidence Assessment", "Assess evidence and confidence"],
    ["04", "Escalation Decision", "Determine the appropriate response"],
    ["05", "Report Generation", "Produce structured reports"],
  ];

  return (
    <section className="workflow">
      {steps.map((step, index) => (
        <div className="workflow-step" key={step[0]}>
          <div className="workflow-number">{step[0]}</div>
          <div>
            <h3>{step[1]}</h3>
            <p>{step[2]}</p>
          </div>
          {index !== steps.length - 1 && <span className="workflow-arrow">→</span>}
        </div>
      ))}
    </section>
  );
}

function Architecture() {
  return (
    <>
      <PageHeading
        eyebrow="SYSTEM DESIGN"
        title="Multi-Agent Architecture"
        description="The high-level workflow connecting monitoring, communication, assessment and reporting."
      />
      <div className="architecture-panel">
        <Workflow />
      </div>
      <section className="agent-grid">
        {agents.map((agent) => <AgentCard key={agent.short} agent={agent} />)}
      </section>
      <div className="info-panel">
        <h3>Design principle</h3>
        <p>
          Findings should be assessed using evidence, confidence and conflict
          resolution rather than automatically treating every signal as a violation.
        </p>
      </div>
    </>
  );
}

function Scenarios() {
  return (
    <>
      <PageHeading
        eyebrow="TEST DESIGN"
        title="Scenario Catalogue"
        description="Twenty documented compliance scenarios, organized by scenario identifier."
      />
      <div className="scenario-summary">
        <div><strong>20</strong><span>Documented scenarios</span></div>
        <div><strong>CS-01</strong><span>First scenario</span></div>
        <div><strong>CS-20</strong><span>Final scenario</span></div>
      </div>
      <section className="scenario-grid">
        {scenarios.map((scenario) => (
          <div className="scenario-card" key={scenario.id}>
            <span className="scenario-icon">▦</span>
            <div><strong>{scenario.id}</strong><small>Scenario documentation</small></div>
            <span className="scenario-arrow">→</span>
          </div>
        ))}
      </section>
      <div className="info-panel">
        <h3>Important scenario examples</h3>
        <p>
          CS-18 addresses a legitimate $450M block trade that must not generate
          an unsupported alert. CS-20 addresses coordination across all four agents.
        </p>
      </div>
    </>
  );
}

function Escalation() {
  return (
    <>
      <PageHeading
        eyebrow="DECISION GOVERNANCE"
        title="Escalation Framework"
        description="A structured approach for evaluating findings and determining appropriate escalation."
      />
      <section className="escalation-list">
        {[
          ["01", "Signal received", "A monitoring agent identifies a signal."],
          ["02", "Evidence reviewed", "Relevant evidence and context are assessed."],
          ["03", "Confidence evaluated", "The system evaluates confidence and conflicting findings."],
          ["04", "Decision determined", "The escalation framework determines the response."],
          ["05", "Report documented", "The outcome is recorded in a structured report."],
        ].map((item) => (
          <div className="escalation-item" key={item[0]}>
            <span>{item[0]}</span>
            <div><h3>{item[1]}</h3><p>{item[2]}</p></div>
          </div>
        ))}
      </section>
      <div className="info-panel">
        <h3>Governance note</h3>
        <p>
          This page represents the designed decision flow. It does not execute
          live compliance decisions or connect to financial systems.
        </p>
      </div>
    </>
  );
}

function Documentation() {
  const docs = [
    ["Requirements", "Functional and non-functional requirements", "docs/requirements/"],
    ["Agent specifications", "Responsibilities and capability definitions", "docs/agents/"],
    ["Architecture", "System design and component structure", "docs/architecture/"],
    ["Communication protocols", "Agent interaction and message design", "docs/protocols/"],
    ["Conflict resolution", "Handling inconsistent agent findings", "docs/conflict-resolution/"],
    ["Escalation", "Decision trees and escalation design", "docs/escalation/"],
    ["Observability", "Monitoring and reporting design", "docs/observability/"],
    ["Scenario tests", "Twenty scenario folders and summary", "tests/scenarios/"],
  ];

  return (
    <>
      <PageHeading
        eyebrow="PROJECT KNOWLEDGE BASE"
        title="Documentation Library"
        description="A directory of the design documentation in the Project 1B repository."
      />
      <div className="documentation-list">
        {docs.map((doc) => (
          <div className="documentation-item" key={doc[0]}>
            <span className="doc-icon">▤</span>
            <div><h3>{doc[0]}</h3><p>{doc[1]}</p><code>{doc[2]}</code></div>
          </div>
        ))}
      </div>
      <a
        className="primary-button github-button"
        href="https://github.com/192211648/Agentic-AI-Compliance-Monitoring-System"
        target="_blank"
        rel="noreferrer"
      >
        Open repository on GitHub ↗
      </a>
    </>
  );
}

export default App;