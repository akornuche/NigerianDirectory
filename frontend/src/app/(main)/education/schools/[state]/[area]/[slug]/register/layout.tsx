import type { Metadata } from 'next';

// A contact form, not content: keep it out of the index (links are still followed).
export const metadata: Metadata = {
  title: 'Request to manage a school listing',
  robots: { index: false, follow: true },
};

export default function RegisterLayout({ children }: { children: React.ReactNode }) {
  return children;
}
