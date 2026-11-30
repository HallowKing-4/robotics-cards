import { useEffect, useRef, useState } from 'react'
import type { Robot } from '../types'
import { CATEGORY_ICONS, CATEGORY_LABELS, HIGH_ROLLER_USD } from '../types'
import { useTilt } from '../hooks'
import { useSpin } from '../useSpin'
import { CardFront } from './Card'
import { TessController } from '../tesseract/controller'
import { TesseractCanvas } from '../tesseract/TesseractCanvas'
import { TesseractControls } from '../tesseract/TesseractControls'

export function Detail({
  robot,
  index,
  onClose,
  onPrev,
  onNext,
}: {
  robot: Robot
  index: number
  onClose: () => void
  onPrev: () => void
  onNext: () => void
}) {
  const [cssFlipped, setCssFlipped] = useState(false)
  const [sbs, setSbs] = useState(false)
  const { ref, handlers, style } = useTilt<HTMLDivElement>(10)
  const sheet = useRef<HTMLDivElement>(null)
  const [ctl] = useState(() => new TessController())
  const live = robot.special === 'dimensions'
  const spin = useSpin({ enabled: !live && !sbs, resetKey: robot.id })
  const flipped = live ? cssFlipped : spin.flipped

  const toggleFlip = () => (live ? setCssFlipped((f) => !f) : spin.flip())
  const flipRef = useRef(toggleFlip)
  flipRef.current = toggleFlip

  useEffect(() => {
    setCssFlipped(false)
    sheet.current?.scrollTo({ top: 0 })
  }, [robot.id])

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose()
      if (e.key === 'ArrowLeft') onPrev()
      if (e.key === 'ArrowRight') onNext()
      if (e.key === 'f' || e.key === 'F') flipRef.current()
    }
    window.addEventListener('keydown', onKey)
    const prev = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    document.documentElement.classList.add('detail-open')
    return () => {
      window.removeEventListener('keydown', onKey)
      document.body.style.overflow = prev
      document.documentElement.classList.remove('detail-open')
    }
  }, [onClose, onPrev, onNext])

  const credit = robot.image.type === 'photo' ? robot.image.credit : null
  const note = robot.image.type === 'photo' ? robot.image.note : undefined

  return (
    <div className="overlay" role="dialog" aria-modal="true" aria-label={robot.name}>
      <div className="backdrop" onClick={onClose} />
      <div className={`sheet tier-${robot.tier.toLowerCase()}`} ref={sheet}>
        <div className="sheet-bar">
          <button type="button" className="icon-btn" onClick={onClose} aria-label="Close">
            ✕
          </button>
          <div className="sheet-nav">
            <button type="button" className="icon-btn" onClick={onPrev} aria-label="Previous card">
              ‹
            </button>
            <button type="button" className="icon-btn" onClick={onNext} aria-label="Next card">
              ›
            </button>
          </div>
        </div>

        <div className={`sheet-body${sbs ? ' sbs' : ''}`}>
          <div className={`hero${sbs ? ' sbs' : ''}`}>
            <div className={`flip-wrap${live ? '' : ' spinnable'}`} ref={ref} style={style} {...handlers} {...(live ? {} : spin.handlers)}>
              <div ref={spin.rootRef} className={`flip${live ? ' css-flip' : ''}${flipped ? ' flipped' : ''}`}>
                <div className={`card big tier-${robot.tier.toLowerCase()}${live ? ' live-card' : ''}`}>
                  <div className="card-inner">
                    <CardFront
                      robot={robot}
                      index={index}
                      large
                      onFlip={toggleFlip}
                      liveArt={live ? <TesseractCanvas ctl={ctl} active={!flipped} /> : undefined}
                    />
                    <div className="face back">
                      <div className="frame">
                        <header className="card-head">
                          <span className="no">Spec sheet</span>
                          <span className="tier-badge">
                            <i className="gem" />
                            {robot.tier}
                          </span>
                        </header>
                        <h3 className="card-name back-name">{robot.name}</h3>
                        <p className="back-lead">{robot.tagline}</p>
                        <dl className="spec-list">
                          <div>
                            <dt>Maker</dt>
                            <dd>{robot.maker}</dd>
                          </div>
                          <div>
                            <dt>Country</dt>
                            <dd>
                              {robot.flag} {robot.region ? `${robot.region}, ` : ""}{robot.country}
                            </dd>
                          </div>
                          <div>
                            <dt>Year</dt>
                            <dd>{robot.year}</dd>
                          </div>
                          {robot.stats.map((s) => (
                            <div key={s.label}>
                              <dt>
                                {s.label}
                                {s.note ? <em> · {s.note}</em> : null}
                              </dt>
                              <dd>{s.value}</dd>
                            </div>
                          ))}
                        </dl>
                        {robot.sections?.map((sec) => (
                          <div key={sec.title}>
                            <h4 className="back-h">{sec.title}</h4>
                            <p className="back-p">{sec.body}</p>
                          </div>
                        ))}
                        {robot.facts.length > 0 && (
                          <>
                            <h4 className="back-h">Facts</h4>
                            <ul className="back-facts">
                              {robot.facts.map((f) => (
                                <li key={f}>{f}</li>
                              ))}
                            </ul>
                          </>
                        )}
                        <h4 className="back-h">Sources</h4>
                        <ul className="back-sources">
                          {robot.sources.map((s) => (
                            <li key={s.url}>
                              <a href={s.url} target="_blank" rel="noopener noreferrer" onClick={(e) => e.stopPropagation()}>
                                {s.label}
                              </a>
                            </li>
                          ))}
                        </ul>
                        <p className="back-credit">
                          {credit ? (
                            <>
                              Image{note ? ` (${note.toLowerCase()})` : ''}:{' '}
                              <a href={credit.source} target="_blank" rel="noopener noreferrer" onClick={(e) => e.stopPropagation()}>
                                {credit.title}
                              </a>{' '}
                              · {credit.author} ·{' '}
                              {credit.licenseUrl ? (
                                <a href={credit.licenseUrl} target="_blank" rel="noopener noreferrer" onClick={(e) => e.stopPropagation()}>
                                  {credit.license}
                                </a>
                              ) : (
                                credit.license
                              )}
                            </>
                          ) : live ? (
                            <>Live render: original WebGL code. All 4D math is computed in float64.</>
                          ) : (
                            <>{robot.fictional ? 'FICTIONAL character. Original stylized art, not official artwork.' : 'Illustration: original stylized artwork.'}</>
                          )}
                        </p>
                      </div>
                      <span className="foil" aria-hidden />
                      <span className="glare" aria-hidden />
                    </div>
                  </div>
                </div>
              </div>
            </div>
            <div className="hero-actions">
              {!sbs && (
                <button type="button" className="flip-hint" onClick={toggleFlip} aria-pressed={flipped}>
                  {flipped ? 'Show front' : live ? 'Flip for the explanation' : 'Flip card'}
                </button>
              )}
              {!live && (
                <button type="button" className={`flip-hint alt${sbs ? ' wide' : ''}`} onClick={() => setSbs((v) => !v)} aria-pressed={sbs}>
                  {sbs ? 'Back to 3D card' : 'Side by side'}
                </button>
              )}
            </div>
            {!live && !sbs && <p className="spin-hint">Drag or flick the card to spin it</p>}
            {live && <TesseractControls ctl={ctl} />}
          </div>

          <div className="info">
            <p className="eyebrow">
              {robot.flag} {robot.maker} · {robot.year}
            </p>
            <h2>{robot.name}</h2>
            <p className="lead">{robot.tagline}</p>
            <div className="chips">
              {robot.categories.map((c) => (
                <span key={c} className="chip static">
                  {CATEGORY_ICONS[c]} {CATEGORY_LABELS[c]}
                </span>
              ))}
              <span className="chip static tier-chip">{robot.tier}</span>
              {(robot.costUsd ?? 0) >= HIGH_ROLLER_USD && !robot.fictional && <span className="chip static rich">💰 High roller</span>}
              {robot.fictional && <span className="chip static fic">FICTIONAL</span>}
            </div>
            {robot.fictional && (
              <p className="fic-note">
                This is a fictional character, not a real robot. Transformers is a trademark of Hasbro and Takara Tomy; this card is an unofficial fan reference with original artwork and no official logos or insignia.
              </p>
            )}
            <p className="desc">{robot.description}</p>

            <h4>Specs</h4>
            <dl className="stat-grid">
              {robot.stats.map((s) => (
                <div key={s.label} className="stat">
                  <dd>{s.value}</dd>
                  <dt>
                    {s.label}
                    {s.note ? <em> · {s.note}</em> : null}
                  </dt>
                </div>
              ))}
            </dl>

            {robot.sections?.map((sec) => (
              <div key={sec.title}>
                <h4>{sec.title}</h4>
                <p className="desc">{sec.body}</p>
              </div>
            ))}

            <h4>Notable facts</h4>
            <ul className="facts">
              {robot.facts.map((f) => (
                <li key={f}>{f}</li>
              ))}
            </ul>

            <h4>Sources</h4>
            <ul className="sources">
              {robot.sources.map((s) => (
                <li key={s.url}>
                  <a href={s.url} target="_blank" rel="noopener noreferrer">
                    {s.label} ↗
                  </a>
                </li>
              ))}
            </ul>

            <p className="credit">
              {credit ? (
                <>
                  Image{note ? ` (${note.toLowerCase()})` : ''}:{' '}
                  <a href={credit.source} target="_blank" rel="noopener noreferrer">
                    {credit.title}
                  </a>{' '}
                  by {credit.author}, {credit.licenseUrl ? <a href={credit.licenseUrl} target="_blank" rel="noopener noreferrer">{credit.license}</a> : credit.license}, via Wikimedia Commons.
                </>
              ) : (
                <>{robot.fictional ? 'Original stylized illustration (not official artwork).' : 'Illustration: original stylized artwork (no licensed photo bundled yet).'}</>
              )}
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
