import { Check, X } from "lucide-react";
import { Reveal } from "@/components/marketing/reveal";

export function Solution() {
  return (
    <section className="relative overflow-hidden border-t border-white/[0.08] bg-[#07070a] py-28 text-white sm:py-36 lg:py-44">
      {/* Central atmospheric spotlight */}
      <div
        className="pointer-events-none absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 size-[650px] rounded-full bg-brand/10 blur-[150px]"
        aria-hidden="true"
      />

      <Reveal className="relative mx-auto max-w-5xl px-4 text-center sm:px-6">
        <div className="inline-flex items-center gap-2 rounded-full border border-white/[0.1] bg-white/[0.04] px-3.5 py-1 text-xs font-semibold uppercase tracking-[0.2em] text-neutral-400">
          <span className="size-1.5 rounded-full bg-brand" />
          The thesis
        </div>

        <h2 className="mx-auto mt-8 max-w-4xl text-balance text-5xl font-black tracking-tighter sm:text-6xl lg:text-7xl">
          <span className="text-brand bg-gradient-to-r from-brand via-orange-400 to-amber-300 bg-clip-text text-transparent">
            One employee
          </span>
          , not a bundle of bots
        </h2>

        <p className="mx-auto mt-7 max-w-2xl text-pretty text-lg leading-relaxed text-neutral-300 sm:text-xl">
          A single AI agent holds the conversation, your calendar, and your
          leads together — not three separate tools handing your customer
          between them, and never pretending to know things it doesn&apos;t.
        </p>

        {/* Visual Comparison: Fragmented Bots vs Unified AI Employee */}
        <div className="mt-16 grid gap-6 text-left sm:grid-cols-2">
          {/* Legacy Bot Stack */}
          <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] p-6 backdrop-blur-md">
            <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-neutral-400">
              <span className="flex size-5 items-center justify-center rounded-full bg-neutral-800 text-neutral-400">
                <X className="size-3" />
              </span>
              The Fragmented Chatbot Stack
            </div>
            <ul className="mt-4 space-y-3 text-sm text-neutral-400">
              <li className="flex items-start gap-2.5">
                <span className="mt-1 size-1.5 shrink-0 rounded-full bg-neutral-600" />
                <span>Chatbot drops customer off at an external Calendly link</span>
              </li>
              <li className="flex items-start gap-2.5">
                <span className="mt-1 size-1.5 shrink-0 rounded-full bg-neutral-600" />
                <span>Hallucinates outdated pricing and service details</span>
              </li>
              <li className="flex items-start gap-2.5">
                <span className="mt-1 size-1.5 shrink-0 rounded-full bg-neutral-600" />
                <span>No human supervision: customers hit dead ends and leave</span>
              </li>
            </ul>
          </div>

          {/* HIRA Autonomous Employee */}
          <div className="relative rounded-2xl border border-brand/30 bg-brand/[0.03] p-6 backdrop-blur-md shadow-[0_0_40px_rgba(231,47,19,0.1)]">
            <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-brand">
              <span className="flex size-5 items-center justify-center rounded-full bg-brand/20 text-brand">
                <Check className="size-3" />
              </span>
              HIRA Autonomous AI Employee
            </div>
            <ul className="mt-4 space-y-3 text-sm text-neutral-200">
              <li className="flex items-start gap-2.5">
                <span className="mt-1 size-1.5 shrink-0 rounded-full bg-brand" />
                <span>Books directly in conversation with live 2-way calendar sync</span>
              </li>
              <li className="flex items-start gap-2.5">
                <span className="mt-1 size-1.5 shrink-0 rounded-full bg-brand" />
                <span>Grounded 100% in your business knowledge with zero guessing</span>
              </li>
              <li className="flex items-start gap-2.5">
                <span className="mt-1 size-1.5 shrink-0 rounded-full bg-brand" />
                <span>Assisted mode default: approve drafts or unleash autonomous action</span>
              </li>
            </ul>
          </div>
        </div>
      </Reveal>
    </section>
  );
}
