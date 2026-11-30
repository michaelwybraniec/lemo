/** Chat shell — production path currently uses public/index.html + app.js (US1). */
export function AppShell() {
  return (
    <div className="lemo-shell">
      <header className="lemo-brand">
        <img src="/lemo.png" alt="Lemo" width={120} height={120} />
        <p className="lemo-purpose">
          Engineering management &amp; operations assistant
        </p>
      </header>
      <main>
        <p className="lemo-muted">
          Prefer the served Client at http://127.0.0.1:8787/ (public shell).
        </p>
      </main>
    </div>
  );
}
