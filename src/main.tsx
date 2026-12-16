import { createRoot } from "react-dom/client";
import App from "./App.tsx";
import "./index.css";

// Cache version for force refresh
const CACHE_VERSION = 'v3.2-reload-loop-fix';

// Admin screens stay open for long working sessions (editing products, etc.) across
// the many deploys a busy day can bring. Auto-reloading mid-task - even once - shows
// up to the admin as the page unexpectedly blinking away their work. Shoppers still
// get the always-fresh-assets behavior below; admin tabs just pick up the new version
// on their next natural navigation instead.
const isAdminPath = window.location.pathname.startsWith('/admin');

// Installing from an admin tab should offer "Jaquart Admin", not the shopper-facing
// manifest - swap the <link rel="manifest"> before the browser reads it.
if (isAdminPath) {
  const manifestLink = document.querySelector<HTMLLinkElement>('link[rel="manifest"]');
  if (manifestLink) manifestLink.href = '/manifest-admin.json';
}

// Register Service Worker for PWA with cache busting
if ('serviceWorker' in navigator) {
  // Was this page already controlled by a service worker when it opened? A visitor's FIRST visit is
  // not: the worker installs and takes control a moment later, and reloading the page for that
  // (as this used to) made every new visitor download the whole shop twice.
  const hadController = !!navigator.serviceWorker.controller;
  // A plain in-memory flag here isn't enough: it resets on every reload, so if an update is
  // still detected right after reloading (e.g. mid-deploy, or a CDN edge still serving the
  // previous sw.js), controllerchange fires again and the page reloads again - forever. This
  // persists across the reload so it only ever force-reloads once per tab session.
  const RELOAD_GUARD = 'cm:sw-reloaded';
  window.addEventListener('load', () => {
    navigator.serviceWorker
      .register('/sw.js?' + CACHE_VERSION)
      .then((registration) => {
        console.log('✅ Service Worker registered successfully:', registration.scope);
        
        // Force update if new version available
        registration.addEventListener('updatefound', () => {
          const newWorker = registration.installing;
          if (newWorker) {
            newWorker.addEventListener('statechange', () => {
              if (newWorker.state === 'installed' && navigator.serviceWorker.controller && !isAdminPath && !sessionStorage.getItem(RELOAD_GUARD)) {
                // New version available, force refresh
                sessionStorage.setItem(RELOAD_GUARD, '1');
                console.log('🔄 New version available, refreshing...');
                newWorker.postMessage({ type: 'SKIP_WAITING' });
                window.location.reload();
              }
            });
          }
        });
        
        // Check for updates more frequently during development
        setInterval(() => {
          registration.update();
        }, 30000); // Check every 30 seconds
      })
      .catch((error) => {
        console.log('❌ Service Worker registration failed:', error);
      });
      
    // Listen for service worker updates
    navigator.serviceWorker.addEventListener('controllerchange', () => {
      if (!hadController || isAdminPath || sessionStorage.getItem(RELOAD_GUARD)) return; // first install: the page is already current
      sessionStorage.setItem(RELOAD_GUARD, '1');
      console.log('🔄 Service Worker updated, reloading page...');
      window.location.reload();
    });
  });
}

// Clear browser cache on load for immediate updates
if (performance.navigation.type === 1) {
  // Page was refreshed
  if ('caches' in window) {
    caches.keys().then((names) => {
      names.forEach(name => {
        if (!name.includes(CACHE_VERSION)) {
          caches.delete(name);
        }
      });
    });
  }
}

// Vite fires this when a page's code (or CSS) fails to preload - e.g. a tab left
// open across a deploy. Reload once to pick up the current version.
window.addEventListener('vite:preloadError', (event) => {
  event.preventDefault();
  if (!sessionStorage.getItem('cm:chunk-reload')) {
    sessionStorage.setItem('cm:chunk-reload', '1');
    window.location.reload();
  }
});

createRoot(document.getElementById("root")!).render(<App />);
