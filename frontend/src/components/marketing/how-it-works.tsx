import { Reveal } from "@/components/marketing/reveal";
import { SectionHeader } from "@/components/marketing/section-header";

const STEPS = [
  {
    step: "1",
    title: "Teach it your business",
    description:
      "Import your website or write FAQs so HIRA can answer from information you actually provided.",
  },
  {
    step: "2",
    title: "Connect WhatsApp",
    description: "Link the WhatsApp Business number your customers already message.",
  },
  {
    step: "3",
    title: "Test it yourself",
    description:
      "Try real conversations in Demo Chat before a single customer sees a reply.",
  },
  {
    step: "4",
    title: "Go live, at your pace",
    description:
      "Start in Assisted Mode reviewing every reply, then switch a business to Autonomous once you trust it.",
  },
];

export function HowItWorks() {
  return (
    <section id="how-it-works" className="scroll-mt-16 border-t border-white/[0.08] bg-[#07070a] py-24 sm:py-32">
      <Reveal className="mx-auto max-w-6xl px-4 sm:px-6">
        <div className="flex flex-col items-center text-center">
          <span className="inline-flex items-center gap-1.5 rounded-full border border-white/[0.08] bg-white/[0.03] px-3 py-1 text-xs font-semibold tracking-wider uppercase text-neutral-400">
            Rapid Deployment
          </span>
          <SectionHeader
            title="Set up in four steps"
            className="mx-auto mt-4 max-w-2xl text-white"
          />
        </div>

        <ol className="relative mt-20 flex flex-col gap-12 lg:grid lg:grid-cols-4 lg:gap-x-8 lg:gap-y-10">
          {/* Vertical line for mobile */}
          <div
            className="absolute inset-y-0 left-[1.125rem] w-px bg-gradient-to-b from-brand via-white/20 to-transparent lg:hidden"
            aria-hidden="true"
          />
          {/* Horizontal line for desktop */}
          <div
            className="absolute inset-x-0 top-[1.125rem] hidden h-px bg-gradient-to-r from-brand/60 via-white/20 to-transparent lg:block"
            aria-hidden="true"
          />

          {STEPS.map((item) => (
            <li key={item.step} className="group relative pl-14 lg:pl-0">
              <span className="absolute left-0 top-0 z-10 flex size-9 items-center justify-center rounded-full bg-brand text-sm font-bold text-brand-foreground shadow-[0_0_15px_rgba(231,47,19,0.5)] transition-transform duration-300 group-hover:scale-110 lg:static">
                {item.step}
              </span>
              <h3 className="mt-5 text-lg font-bold tracking-tight text-white group-hover:text-brand transition-colors">
                {item.title}
              </h3>
              <p className="mt-2.5 text-sm leading-relaxed text-neutral-400">
                {item.description}
              </p>
            </li>
          ))}
        </ol>
      </Reveal>
    </section>
  );
}
