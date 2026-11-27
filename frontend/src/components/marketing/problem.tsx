import { Clock, MessageSquareOff, Users, ArrowUpRight } from "lucide-react";
import { Reveal } from "@/components/marketing/reveal";
import { SectionHeader } from "@/components/marketing/section-header";

const PROBLEMS = [
  {
    icon: Clock,
    stat: "68%",
    statLabel: "drop-off after 15 min",
    title: "Customers message outside business hours",
    description:
      "A question at 9pm sits unanswered until morning — and by then, they've often already messaged someone else.",
  },
  {
    icon: MessageSquareOff,
    stat: "3.5 hrs",
    statLabel: "spent on repetitive replies",
    title: "Every reply competes with running the business",
    description:
      "Answering the same questions about hours, pricing, and availability takes time away from the customers already in front of you.",
  },
  {
    icon: Users,
    stat: "42%",
    statLabel: "leads lost without follow-up",
    title: "Leads and follow-ups fall through the cracks",
    description:
      "Without a system tracking every conversation, it's easy to lose track of who still needs a reply, a booking, or a follow-up.",
  },
];

export function Problem() {
  return (
    <section className="relative overflow-hidden border-t border-white/[0.08] bg-[#09090d] py-24 sm:py-32">
      {/* Ambient background light */}
      <div
        className="pointer-events-none absolute left-1/2 top-0 -translate-x-1/2 -translate-y-1/2 size-[600px] rounded-full bg-brand/5 blur-[120px]"
        aria-hidden="true"
      />

      <Reveal className="relative mx-auto max-w-6xl px-4 sm:px-6">
        <div className="flex flex-col items-center text-center">
          <span className="inline-flex items-center gap-1.5 rounded-full border border-white/[0.08] bg-white/[0.03] px-3 py-1 text-xs font-semibold tracking-wider uppercase text-neutral-400">
            The Cost of Inaction
          </span>
          <SectionHeader
            title="WhatsApp is where your customers already are — and where they expect a fast reply"
            className="mx-auto mt-4 max-w-2xl text-white"
          />
        </div>

        <div className="mt-16 grid gap-6 sm:grid-cols-3">
          {PROBLEMS.map((problem) => (
            <div
              key={problem.title}
              className="group relative flex flex-col justify-between overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02] p-8 backdrop-blur-xl transition-all duration-300 hover:border-white/[0.2] hover:bg-white/[0.04] hover:-translate-y-1 hover:shadow-[0_20px_40px_rgba(0,0,0,0.5)]"
            >
              {/* Subtle top edge specular highlight */}
              <div
                className="absolute inset-x-0 top-0 h-px bg-gradient-to-r from-transparent via-white/20 to-transparent opacity-0 transition-opacity duration-300 group-hover:opacity-100"
                aria-hidden="true"
              />

              <div>
                <div className="flex items-center justify-between">
                  <div className="flex size-12 items-center justify-center rounded-xl border border-white/[0.1] bg-white/[0.04] text-neutral-300 transition-colors group-hover:border-brand/40 group-hover:text-brand group-hover:bg-brand/10">
                    <problem.icon className="size-5" aria-hidden="true" />
                  </div>
                  <span className="text-right">
                    <span className="block font-mono text-sm font-bold text-white">
                      {problem.stat}
                    </span>
                    <span className="block text-[10px] uppercase tracking-wider text-neutral-400">
                      {problem.statLabel}
                    </span>
                  </span>
                </div>

                <h3 className="mt-6 text-lg font-semibold tracking-tight text-white">
                  {problem.title}
                </h3>
                <p className="mt-3 text-sm leading-relaxed text-neutral-400">
                  {problem.description}
                </p>
              </div>

              <div className="mt-6 flex items-center gap-1 text-xs font-medium text-neutral-400 transition-colors group-hover:text-brand">
                <span>The HIRA fix</span>
                <ArrowUpRight className="size-3.5 transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5" />
              </div>
            </div>
          ))}
        </div>
      </Reveal>
    </section>
  );
}
