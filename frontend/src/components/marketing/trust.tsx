import { CheckCircle2, ShieldCheck, Sparkles, Zap } from "lucide-react";
import { Reveal } from "@/components/marketing/reveal";

const TRUST_ITEMS = [
  { label: "Replies automatically", icon: Zap },
  { label: "Books appointments", icon: Sparkles },
  { label: "Uses your Business Knowledge", icon: ShieldCheck },
  { label: "Escalates to humans", icon: CheckCircle2 },
];

export function Trust() {
  return (
    <section className="border-y border-white/[0.06] bg-[#070709] py-8 sm:py-10">
      <Reveal className="mx-auto max-w-6xl px-4 sm:px-6">
        <h2 className="sr-only">What HIRA does today</h2>
        <div className="flex flex-col items-center justify-between gap-4 sm:flex-row">
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-neutral-400">
            Engineered Capabilities
          </p>
          <ul className="flex flex-wrap items-center justify-center gap-x-8 gap-y-3 text-sm text-neutral-300">
            {TRUST_ITEMS.map((item) => (
              <li
                key={item.label}
                className="flex items-center gap-2 font-medium transition-colors hover:text-white"
              >
                <span className="flex size-5 items-center justify-center rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400">
                  <item.icon className="size-3 shrink-0" aria-hidden="true" />
                </span>
                <span>{item.label}</span>
              </li>
            ))}
          </ul>
        </div>
      </Reveal>
    </section>
  );
}
