import Link from "next/link";
import { StoneveilEmblem } from "@/components/marketing/stoneveil-emblem";

export function SiteFooter() {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="border-t border-white/[0.08] bg-[#060608] py-14 text-sm text-neutral-400">
      <div className="mx-auto max-w-6xl px-4 sm:px-6">
        <div className="flex flex-col gap-10 md:flex-row md:items-start md:justify-between">
          {/* Brand info */}
          <div className="max-w-sm space-y-3">
            <Link href="/" className="inline-flex items-center gap-2.5">
              <StoneveilEmblem className="size-6" showGlow />
              <div className="flex items-baseline gap-1.5">
                <span className="font-extrabold tracking-tight text-white text-base">
                  HIRA
                </span>
                <span className="text-[10px] font-semibold tracking-wider uppercase text-neutral-400 bg-white/[0.06] border border-white/[0.08] px-1.5 py-0.5 rounded">
                  by Stoneveil
                </span>
              </div>
            </Link>
            <p className="text-xs leading-relaxed text-neutral-400">
              The AI employee businesses hire to answer customers on WhatsApp & Instagram,
              schedule appointments, and follow up on every lead — grounded in verified knowledge.
            </p>
            <div className="flex items-center gap-2 pt-2">
              <span className="flex size-2 rounded-full bg-emerald-500 shadow-[0_0_8px_rgba(16,185,129,0.8)]" />
              <span className="text-xs font-mono text-neutral-400">Built for customer conversations</span>
            </div>
          </div>

          {/* Links columns */}
          <div className="flex flex-wrap gap-x-12 gap-y-6">
            <div className="space-y-2.5">
              <p className="text-xs font-semibold tracking-wider uppercase text-neutral-200">
                Product
              </p>
              <ul className="space-y-2 text-xs">
                <li>
                  <Link href="/#features" className="hover:text-white transition-colors">
                    Features
                  </Link>
                </li>
                <li>
                  <Link href="/#how-it-works" className="hover:text-white transition-colors">
                    How it works
                  </Link>
                </li>
                <li>
                  <Link href="/#faq" className="hover:text-white transition-colors">
                    FAQ
                  </Link>
                </li>
                <li>
                  <Link href="/sign-in" className="hover:text-white transition-colors">
                    Sign in
                  </Link>
                </li>
                <li>
                  <Link href="/sign-up" className="hover:text-white transition-colors">
                    Get started
                  </Link>
                </li>
              </ul>
            </div>

            <div className="space-y-2.5">
              <p className="text-xs font-semibold tracking-wider uppercase text-neutral-200">
                Company & Legal
              </p>
              <ul className="space-y-2 text-xs">
                <li>
                  <Link href="/company" className="hover:text-white transition-colors">
                    Company
                  </Link>
                </li>
                <li>
                  <Link href="/contact" className="hover:text-white transition-colors">
                    Contact
                  </Link>
                </li>
                <li>
                  <Link href="/privacy" className="hover:text-white transition-colors">
                    Privacy
                  </Link>
                </li>
                <li>
                  <Link href="/terms" className="hover:text-white transition-colors">
                    Terms
                  </Link>
                </li>
                <li>
                  <Link href="/data-deletion" className="hover:text-white transition-colors">
                    Data Deletion
                  </Link>
                </li>
              </ul>
            </div>
          </div>
        </div>

        {/* Bottom bar */}
        <div className="mt-12 flex flex-col items-center justify-between gap-4 border-t border-white/[0.06] pt-6 text-xs text-neutral-400 sm:flex-row">
          <p>&copy; {currentYear} HIRA. All rights reserved.</p>
          <p className="text-neutral-400">
            Engineered by Stoneveil for WhatsApp-first & Instagram-first enterprises.
          </p>
        </div>
      </div>
    </footer>
  );
}
