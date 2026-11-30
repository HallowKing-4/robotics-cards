export type Tier = 'Common' | 'Rare' | 'Epic' | 'Legendary' | 'Mythic' | 'Legend'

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
  kind: 'humanoid' | 'arm' | 'implement' | 'pod' | 'rover' | 'sub' | 'hand' | 'tesseract' | 'aircraft' | 'quad' | 'tank' | 'vessel' | 'bot' | 'nano' | 'dog' | 'mech'
  hue: number
  /** art sub-style (e.g. which Cybertronian silhouette for kind 'mech') */
  variant?: string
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
  /** true for fictional characters (Fiction / Legends) */
  fictional?: boolean
  /** approximate cost in US dollars; >= $1M earns the High roller tag */
  costUsd?: number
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

/** 'Legend' (fictional characters) sorts last so real robots lead the rarity sort */
export const TIER_ORDER: Tier[] = ['Legend', 'Common', 'Rare', 'Epic', 'Legendary', 'Mythic']
export const HIGH_ROLLER_USD = 1_000_000

export const CATEGORY_LABELS: Record<string, string> = {
  humanoid: 'Humanoid',
  quadruped: 'Quadruped',
  industrial: 'Industrial arm',
  space: 'Space & planetary',
  surgical: 'Surgical',
  drone: 'Drones & aerial',
  research: 'Research',
  consumer: 'Consumer',
  agricultural: 'Agricultural',
  mobility: 'Mobility',
  polar: 'Polar',
  marine: 'Marine',
  medical: 'Medical & assistive',
  service: 'Service & logistics',
  dimensions: 'Dimensions',
  defense: 'Defense & military',
  software: 'Internet & software bots',
  nano: 'Nano',
  fiction: 'Fiction / Legends',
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
  defense: '🛡️',
  software: '🌐',
  nano: '🧬',
  fiction: '🛸',
}
