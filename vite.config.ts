import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  // Relative base so the build works from any host/path (LAN IP, GitHub Pages, etc.)
  base: './',
  plugins: [react(), tailwindcss()],
  // Emit chapter JSON as JSON.parse("...") — parses far faster than JS object literals on tablets
  json: { stringify: true },
  build: {
    chunkSizeWarningLimit: 7000,
  },
  server: {
    host: '0.0.0.0',
    port: 5175,
    strictPort: true,
    allowedHosts: true,
  },
  preview: {
    host: '0.0.0.0',
    port: 5175,
    strictPort: true,
    allowedHosts: true,
  },
});
