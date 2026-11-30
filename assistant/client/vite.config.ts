import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

/** Optional Vite path — ship UI is `public/` served by lemo-client. */
export default defineConfig({
  plugins: [react()],
  server: { port: 5173, proxy: { "/sessions": "http://127.0.0.1:8787", "/health": "http://127.0.0.1:8787", "/v1": "http://127.0.0.1:8787", "/settings": "http://127.0.0.1:8787", "/catalogue": "http://127.0.0.1:8787", "/outputs": "http://127.0.0.1:8787", "/capabilities": "http://127.0.0.1:8787", "/deliverables": "http://127.0.0.1:8787", "/disclosure": "http://127.0.0.1:8787", "/setup": "http://127.0.0.1:8787", "/palette": "http://127.0.0.1:8787" } },
  build: { outDir: "dist", emptyOutDir: true },
});
