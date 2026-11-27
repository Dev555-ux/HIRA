"use client";

import { Menu, X } from "lucide-react";
import Link from "next/link";
import { useState } from "react";
import { StoneveilEmblem } from "@/components/marketing/stoneveil-emblem";
import { Button } from "@/components/ui/button";

const NAV_LINKS = [
  { href: "/#features", label: "Features" },
  { href: "/#how-it-works", label: "How it works" },
  { href: "/#faq", label: "FAQ" },
];

export function SiteHeader() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  return (
    <header className="sticky top-0 z-40 w-full border-b border-white/[0.08] bg-[#08080a]/85 backdrop-blur-md transition-all">
      <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-4 sm:px-6">
        {/* Brand Lockup */}
        <Link
          href="/"
          className="group flex items-center gap-2.5 transition-opacity hover:opacity-90 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand/50 rounded-lg p-1"
        >
          <StoneveilEmblem className="size-7" showGlow />
          <div className="flex items-baseline gap-1.5">
            <span className="font-extrabold tracking-tight text-white text-lg">
              HIRA
            </span>
            <span className="hidden sm:inline-flex items-center text-[10px] font-semibold tracking-wider uppercase text-neutral-400 bg-white/[0.06] border border-white/[0.08] px-1.5 py-0.5 rounded">
              by Stoneveil
            </span>
          </div>
        </Link>

        {/* Primary Nav */}
        <nav aria-label="Primary" className="hidden items-center gap-8 md:flex">
          {NAV_LINKS.map((link) => (
            <Link
              key={link.href}
              href={link.href}
              className="text-sm font-medium text-neutral-400 transition-colors hover:text-white"
            >
              {link.label}
            </Link>
          ))}
        </nav>

        {/* Right CTA Actions & Status */}
        <div className="flex items-center gap-3">
          {/* Product focus */}
          <div className="hidden lg:flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-[11px] font-medium text-emerald-400">
            <span className="relative flex size-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full size-2 bg-emerald-500"></span>
            </span>
            <span>WhatsApp-first</span>
          </div>

          <Button
            type="button"
            variant="ghost"
            size="icon"
            className="text-neutral-300 hover:bg-white/[0.06] hover:text-white md:hidden"
            aria-expanded={mobileMenuOpen}
            aria-controls="marketing-mobile-menu"
            aria-label={mobileMenuOpen ? "Close navigation menu" : "Open navigation menu"}
            onClick={() => setMobileMenuOpen((open) => !open)}
          >
            {mobileMenuOpen ? <X aria-hidden="true" /> : <Menu aria-hidden="true" />}
          </Button>

          <Button
            asChild
            variant="ghost"
            size="sm"
            className="hidden text-neutral-300 hover:bg-white/[0.06] hover:text-white sm:inline-flex"
          >
            <Link href="/sign-in">Sign in</Link>
          </Button>

          <Button
            asChild
            size="sm"
            className="relative overflow-hidden bg-brand text-brand-foreground font-semibold shadow-[0_0_20px_rgba(231,47,19,0.35)] hover:bg-brand/90 hover:shadow-[0_0_25px_rgba(231,47,19,0.5)] transition-all"
          >
            <Link href="/sign-up">
              Get started
            </Link>
          </Button>
        </div>
      </div>
      {mobileMenuOpen && (
        <nav
          id="marketing-mobile-menu"
          aria-label="Primary"
          className="border-t border-white/[0.08] bg-[#08080a]/95 px-4 py-3 backdrop-blur-md md:hidden"
        >
          <div className="mx-auto grid max-w-6xl gap-1 sm:px-2">
            {NAV_LINKS.map((link) => (
              <Link
                key={link.href}
                href={link.href}
                className="rounded-md px-3 py-2.5 text-sm font-medium text-neutral-300 transition-colors hover:bg-white/[0.06] hover:text-white focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand/50"
                onClick={() => setMobileMenuOpen(false)}
              >
                {link.label}
              </Link>
            ))}
            <Link
              href="/sign-in"
              className="rounded-md px-3 py-2.5 text-sm font-medium text-neutral-300 transition-colors hover:bg-white/[0.06] hover:text-white focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand/50 sm:hidden"
              onClick={() => setMobileMenuOpen(false)}
            >
              Sign in
            </Link>
          </div>
        </nav>
      )}
    </header>
  );
}
