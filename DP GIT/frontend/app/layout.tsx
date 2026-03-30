import type { Metadata, Viewport } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ 
  subsets: ['latin'],
  variable: '--font-inter',
})

export const metadata: Metadata = {
  title: 'AI Health Assistant - Symptom Checker',
  description: 'Intelligent disease prediction based on your symptoms. Get instant health insights with AI-powered analysis.',
  keywords: ['health', 'symptoms', 'disease prediction', 'AI', 'medical assistant'],
}

export const viewport: Viewport = {
  themeColor: '#4A90D9',
  width: 'device-width',
  initialScale: 1,
}

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode
}>) {
  return (
    <html lang="en">
      <body className={`${inter.variable} font-sans antialiased`}>
        {children}
      </body>
    </html>
  )
}
