import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'GROWW Pulse Analyzer',
  description: 'Automated review thematic insight engine and newsletter distributor.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
