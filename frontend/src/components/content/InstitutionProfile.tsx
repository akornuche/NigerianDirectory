/**
 * Long-form institution profile: sourced sections and an FAQ.
 *
 * Each section carries the pages its facts came from, shown under the section
 * so a reader can check any claim. The FAQ is rendered as plain HTML
 * (<details>) so every answer is in the server HTML, and as FAQPage
 * structured data for search engines and AI answer engines.
 */

export interface ProfileSource {
  title?: string;
  url: string;
}

export interface ProfileSection {
  id: string;
  title: string;
  paragraphs?: string[];
  items?: { name: string; detail?: string }[];
  sources?: ProfileSource[];
}

export interface InstitutionProfileData {
  updated?: string;
  sections?: ProfileSection[];
  faqs?: { q: string; a: string }[];
}

function hostOf(url: string) {
  try {
    return new URL(url).hostname.replace(/^www\./, '');
  } catch {
    return url;
  }
}

export function faqJsonLd(profile: InstitutionProfileData | null | undefined, pageUrl: string) {
  if (!profile?.faqs?.length) return null;
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    '@id': `${pageUrl}#faq`,
    mainEntity: profile.faqs.map((f) => ({
      '@type': 'Question',
      name: f.q,
      acceptedAnswer: { '@type': 'Answer', text: f.a },
    })),
  };
}

export default function InstitutionProfile({ profile, name }: { profile: InstitutionProfileData; name: string }) {
  const sections = profile.sections || [];
  const faqs = profile.faqs || [];
  return (
    <div className="space-y-16">
      {sections.length > 2 && (
        <nav aria-label={`On this page: ${name}`} className="border border-rule bg-white p-6">
          <p className="text-xs font-semibold uppercase tracking-wider text-ink-muted">On this page</p>
          <ul className="mt-3 grid gap-x-6 gap-y-2 sm:grid-cols-2">
            {sections.map((s) => (
              <li key={s.id}>
                <a href={`#${s.id}`} className="text-[15px] font-medium text-primary-700 hover:text-secondary-500 hover:underline">
                  {s.title}
                </a>
              </li>
            ))}
            {faqs.length > 0 && (
              <li>
                <a href="#faq" className="text-[15px] font-medium text-primary-700 hover:text-secondary-500 hover:underline">
                  Frequently asked questions
                </a>
              </li>
            )}
          </ul>
        </nav>
      )}

      {sections.map((s) => (
        <section key={s.id} id={s.id} className="scroll-mt-28">
          <h2 className="text-2xl font-bold leading-tight text-ink lg:text-3xl">{s.title}</h2>
          <div className="mt-5 space-y-4 text-[17px] leading-relaxed text-ink-2">
            {s.paragraphs?.map((p, i) => <p key={i}>{p}</p>)}
          </div>
          {s.items && s.items.length > 0 && (
            <ul className="mt-6 grid gap-3 sm:grid-cols-2">
              {s.items.map((it, i) => (
                <li key={i} className="border border-rule bg-white p-4">
                  <p className="font-semibold text-ink">{it.name}</p>
                  {it.detail && <p className="mt-1 text-[15px] leading-relaxed text-ink-2">{it.detail}</p>}
                </li>
              ))}
            </ul>
          )}
          {s.sources && s.sources.length > 0 && (
            <p className="mt-5 text-sm text-ink-muted">
              Sources:{' '}
              {s.sources.map((src, i) => (
                <span key={src.url}>
                  {i > 0 && ' · '}
                  <a href={src.url} target="_blank" rel="nofollow noopener noreferrer" className="underline underline-offset-2 hover:text-ink">
                    {src.title || hostOf(src.url)}
                  </a>
                </span>
              ))}
            </p>
          )}
        </section>
      ))}

      {faqs.length > 0 && (
        <section id="faq" className="scroll-mt-28">
          <h2 className="text-2xl font-bold leading-tight text-ink lg:text-3xl">Frequently asked questions about {name}</h2>
          <div className="mt-6 divide-y divide-rule border-y border-rule">
            {faqs.map((f, i) => (
              <details key={i} className="group py-5" open={i < 3}>
                <summary className="flex min-h-[44px] cursor-pointer list-none items-start justify-between gap-4 text-lg font-semibold text-ink">
                  <h3 className="text-lg font-semibold">{f.q}</h3>
                  <span aria-hidden="true" className="mt-1 text-ink-muted transition-transform group-open:rotate-45">+</span>
                </summary>
                <p className="mt-3 text-[17px] leading-relaxed text-ink-2">{f.a}</p>
              </details>
            ))}
          </div>
        </section>
      )}

      {profile.updated && (
        <p className="text-sm text-ink-muted">
          Profile last checked against its sources on {new Date(profile.updated).toLocaleDateString('en-NG', { day: 'numeric', month: 'long', year: 'numeric' })}.
          Details such as fees, cut-off marks and principal officers change; confirm them with the university before acting on them.
        </p>
      )}
    </div>
  );
}
