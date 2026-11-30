import { createRoot } from "react-dom/client";
import { AppShell } from "./shell/AppShell";
import "../public/tokens.css";

createRoot(document.getElementById("root")!).render(<AppShell />);
