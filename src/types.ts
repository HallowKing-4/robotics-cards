export type Tier = 'Common' | 'Rare' | 'Epic' | 'Legendary' | 'Mythic'

export interface Stat {
  label: string
  value: string
  note?: string
}

export interface PhotoImage {
  type: 'photo'
  src: string
  position?: string
  studio?: boolean
  transparent?: boolean
  note?: string
  credit: {
    title: string
    author: string
    license: string
    licenseUrl?: string | null
    source: string
  }
}

export interface ArtImage {
  type: 'art'
  kind: 'humanoid' | 'arm' | 'implement' | 'pod' | 'rover' | 'sub' | 'hand' | 'tesseract'
  hue: number
}

export interface Robot {
  id: string
  name: string
  shortName?: string
  maker: string
  country: string
  region?: string
  /** 'dimensions' = a live interactive card (WebGL tesseract) instead of a robot photo */
  special?: 'dimensions'
  /** optional plain-language sections shown before Facts */
  sections?: { title: string; body: string }[]
  flag: string
  year: number
  categories: string[]
  tier: Tier
  tagline: string
  description: string
  stats: Stat[]
  facts: string[]
  image: PhotoImage | ArtImage
  sources: { label: string; url: string }[]
}

export const TIER_ORDER: Tier[] = ['Common', 'Rare', 'Epic', 'Legendary', 'Mythic']

export const CATEGORY_LABELS: Record<string, string> = {
  humanoid: 'Humanoid',
  quadruped: 'Quadruped',
  industrial: 'Industrial arm',
  space: 'Space & planetary',
  surgical: 'Surgical',
  drone: 'Drone',
  research: 'Research',
  consumer: 'Consumer',
  agricultural: 'Agricultural',
  mobility: 'Mobility',
  polar: 'Polar',
  marine: 'Marine',
  medical: 'Medical & assistive',
  service: 'Service & logistics',
  dimensions: 'Dimensions',
}

export const CATEGORY_ICONS: Record<string, string> = {
  humanoid: '🤖',
  quadruped: '🐕',
  industrial: '🦾',
  space: '🪐',
  surgical: '🩺',
  drone: '🚁',
  research: '🔬',
  consumer: '🏠',
  agricultural: '🌾',
  mobility: '🛺',
  polar: '🧊',
  marine: '🌊',
  medical: '🦿',
  service: '📦',
  dimensions: '🌀',
}
