import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'
import { VitePWA } from 'vite-plugin-pwa'

export default defineConfig({
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      // Bump cacheId so installed home-screen PWAs drop the old precache.
      includeAssets: ['apple-touch-icon.png', 'favicon.svg'],
      manifest: {
        name: 'RoboCodex: Robotics Encyclopedia Cards',
        short_name: 'RoboCodex',
        description: 'An encyclopedia of real robots, presented as collectible holographic cards.',
        theme_color: '#04050c',
        background_color: '#04050c',
        display: 'standalone',
        orientation: 'any',
        start_url: '/',
        scope: '/',
        categories: ['education', 'reference', 'entertainment'],
        icons: [
          { src: 'icons/icon-192.png', sizes: '192x192', type: 'image/png' },
          { src: 'icons/icon-512.png', sizes: '512x512', type: 'image/png' },
          { src: 'icons/icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      workbox: {
        globPatterns: ['**/*.{js,css,html,svg,png,webp,woff2,json,ico}'],
        navigateFallback: '/index.html',
        cleanupOutdatedCaches: true,
        globIgnores: ['**/vercel.json'],
        cacheId: 'robocodex-v3',
        skipWaiting: true,
        clientsClaim: true,
      },
    }),
  ],
})
