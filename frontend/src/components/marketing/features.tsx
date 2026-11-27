import {
  BookOpen,
  CalendarClock,
  CheckCheck,
  Inbox,
  ShieldAlert,
  Target,
  FileText,
  Calendar,
  Lock,
  MessageCircle,
} from "lucide-react";
import { Reveal } from "@/components/marketing/reveal";
import { SectionHeader } from "@/components/marketing/section-header";

export function Features() {
  return (
    <section id="features" className="scroll-mt-16 border-t border-white/[0.08] bg-[#09090d] py-24 sm:py-32">
      <Reveal className="mx-auto max-w-6xl px-4 sm:px-6">
        <div className="flex flex-col items-center text-center">
          <span className="inline-flex items-center gap-1.5 rounded-full border border-white/[0.08] bg-white/[0.03] px-3 py-1 text-xs font-semibold tracking-wider uppercase text-neutral-400">
            System Capabilities
          </span>
          <SectionHeader
            title="Everything the front desk does, minus the wait"
            className="mx-auto mt-4 max-w-2xl text-white"
          />
        </div>

        {/* Bento Grid */}
        <div className="mt-16 grid grid-cols-1 gap-6 md:grid-cols-3">
          {/* Card 1: Knowledge Base (Large - 2 Cols) */}
          <div className="group relative overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02] p-8 backdrop-blur-xl transition-all duration-300 hover:border-white/[0.2] hover:bg-white/[0.04] md:col-span-2">
            <div className="flex items-start justify-between">
              <div className="flex size-12 items-center justify-center rounded-xl border border-white/[0.1] bg-white/[0.04] text-brand">
                <BookOpen className="size-6" aria-hidden="true" />
              </div>
              <span className="inline-flex items-center gap-1.5 rounded-full border border-emerald-500/20 bg-emerald-500/10 px-2.5 py-1 text-xs font-medium text-emerald-400">
                0% Hallucination Guarantee
              </span>
            </div>

            <div className="mt-6">
              <h3 className="text-xl font-bold tracking-tight text-white">Knowledge base</h3>
              <p className="mt-2 text-sm leading-relaxed text-neutral-300 max-w-xl">
                Every answer comes from what you&apos;ve actually told HIRA — imported from your website or written as FAQs — never a generic guess.
              </p>
            </div>

            {/* Simulated document grounding snippet */}
            <div className="mt-6 flex flex-wrap gap-2 pt-2">
              <div className="inline-flex items-center gap-1.5 rounded-lg border border-white/[0.06] bg-black/40 px-3 py-1.5 text-xs text-neutral-300 font-mono">
                <FileText className="size-3.5 text-brand" />
                <span>services_pricing_2026.pdf</span>
              </div>
              <div className="inline-flex items-center gap-1.5 rounded-lg border border-white/[0.06] bg-black/40 px-3 py-1.5 text-xs text-neutral-300 font-mono">
                <FileText className="size-3.5 text-brand" />
                <span>clinic_faq_grounded.docx</span>
              </div>
              <div className="inline-flex items-center gap-1.5 rounded-lg border border-white/[0.06] bg-black/40 px-3 py-1.5 text-xs text-neutral-300 font-mono">
                <FileText className="size-3.5 text-brand" />
                <span>https://yourbusiness.com/hours</span>
              </div>
            </div>
          </div>

          {/* Card 2: Appointment Booking (1 Col) */}
          <div className="group relative overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02] p-8 backdrop-blur-xl transition-all duration-300 hover:border-white/[0.2] hover:bg-white/[0.04]">
            <div className="flex size-12 items-center justify-center rounded-xl border border-white/[0.1] bg-white/[0.04] text-brand">
              <CalendarClock className="size-6" aria-hidden="true" />
            </div>

            <div className="mt-6">
              <h3 className="text-xl font-bold tracking-tight text-white">Appointment booking</h3>
              <p className="mt-2 text-sm leading-relaxed text-neutral-300">
                No back-and-forth to find a time that works. HIRA Calendar checks real availability and books, reschedules, or cancels — no setup required, with optional Google Calendar sync.
              </p>
            </div>

            <div className="mt-6 inline-flex items-center gap-2 rounded-lg border border-white/[0.06] bg-black/40 px-3 py-2 text-xs text-neutral-300 font-mono">
              <Calendar className="size-3.5 text-emerald-400" />
              <span>Google Calendar 2-Way Live</span>
            </div>
          </div>

          {/* Card 3: Assisted or Autonomous (1 Col) */}
          <div className="group relative overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02] p-8 backdrop-blur-xl transition-all duration-300 hover:border-white/[0.2] hover:bg-white/[0.04]">
            <div className="flex size-12 items-center justify-center rounded-xl border border-white/[0.1] bg-white/[0.04] text-brand">
              <CheckCheck className="size-6" aria-hidden="true" />
            </div>

            <div className="mt-6">
              <h3 className="text-xl font-bold tracking-tight text-white">Assisted or Autonomous</h3>
              <p className="mt-2 text-sm leading-relaxed text-neutral-300">
                You stay in control for as long as you want — review every reply and booking, or switch to fully autonomous once you trust it.
              </p>
            </div>

            <div className="mt-6 flex items-center justify-between rounded-lg border border-white/[0.06] bg-black/40 px-3 py-2 text-xs">
              <span className="text-neutral-400">Assisted Mode</span>
              <span className="font-semibold text-brand">1-Click Approve</span>
            </div>
          </div>

          {/* Card 4: Escalation to a human (1 Col) */}
          <div className="group relative overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02] p-8 backdrop-blur-xl transition-all duration-300 hover:border-white/[0.2] hover:bg-white/[0.04]">
            <div className="flex size-12 items-center justify-center rounded-xl border border-white/[0.1] bg-white/[0.04] text-brand">
              <ShieldAlert className="size-6" aria-hidden="true" />
            </div>

            <div className="mt-6">
              <h3 className="text-xl font-bold tracking-tight text-white">Escalation to a human</h3>
              <p className="mt-2 text-sm leading-relaxed text-neutral-300">
                Customers never get stuck with a guess. Uncertain or sensitive conversations are flagged and handed to a person on your team.
              </p>
            </div>

            <div className="mt-6 inline-flex items-center gap-2 rounded-lg border border-amber-500/20 bg-amber-500/10 px-3 py-1.5 text-xs text-amber-400">
              <Lock className="size-3.5" />
              <span>Full Context Preserved</span>
            </div>
          </div>

          {/* Card 5: Unified inbox & Lead pipeline (Large - 2 Cols) */}
          <div className="group relative overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02] p-8 backdrop-blur-xl transition-all duration-300 hover:border-white/[0.2] hover:bg-white/[0.04] md:col-span-2">
            <div className="flex items-start justify-between">
              <div className="flex size-12 items-center justify-center rounded-xl border border-white/[0.1] bg-white/[0.04] text-brand">
                <Inbox className="size-6" aria-hidden="true" />
              </div>
              <div className="flex items-center gap-2">
                <span className="inline-flex items-center gap-1 rounded-full border border-emerald-500/20 bg-emerald-500/10 px-2.5 py-1 text-xs text-emerald-400">
                  <MessageCircle className="size-3" /> WhatsApp
                </span>
                <span className="inline-flex items-center gap-1 rounded-full border border-pink-500/20 bg-pink-500/10 px-2.5 py-1 text-xs text-pink-400">
                  Instagram DM
                </span>
              </div>
            </div>

            <div className="mt-6 grid gap-6 sm:grid-cols-2">
              <div>
                <h3 className="text-xl font-bold tracking-tight text-white">Unified inbox</h3>
                <p className="mt-2 text-sm leading-relaxed text-neutral-300">
                  One place for the whole customer relationship — every conversation, appointment, and lead, with nothing lost in a separate spreadsheet.
                </p>
              </div>

              <div>
                <div className="flex items-center gap-2">
                  <Target className="size-4 text-brand" />
                  <h3 className="text-xl font-bold tracking-tight text-white">Lead pipeline</h3>
                </div>
                <p className="mt-2 text-sm leading-relaxed text-neutral-300">
                  No lead falls through the cracks. Every conversation that looks like one is tracked automatically — new, contacted, qualified, won.
                </p>
              </div>
            </div>
          </div>
        </div>
      </Reveal>
    </section>
  );
}
