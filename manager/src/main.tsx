import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { addCollection } from '@iconify/react'
import tablerIcons from '@iconify-json/tabler/icons.json'
import lucideIcons from '@iconify-json/lucide/icons.json'
import './index.css'
import App from './App.tsx'

// ponytail: Bundled offline — zero runtime calls to Iconify's API, eliminating broken icon images
addCollection(tablerIcons)
addCollection(lucideIcons)

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
