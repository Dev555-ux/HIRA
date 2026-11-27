import { Reveal } from "@/components/marketing/reveal";
import { SectionHeader } from "@/components/marketing/section-header";

export const FAQS = [
  {
    question: "Is HIRA a chatbot?",
    answer:
      "No. A chatbot answers messages and stops there. HIRA is an AI employee — it holds the whole job: the conversation, your calendar, and your leads, together, grounded in what you've told it about your business.",
  },
  {
    question: "Does HIRA reply to my customers automatically?",
    answer:
      "It depends on the mode you choose. In Assisted Mode — the default — HIRA drafts every reply and proposed booking, and you approve, edit, or reject it before anything is sent. In Autonomous Mode, HIRA sends replies and makes bookings on its own. Most businesses start in Assisted Mode and move to Autonomous once they trust the AI's replies.",
  },
  {
    question: "What happens if HIRA doesn't know the answer?",
    answer:
      "It escalates the conversation to a human instead of guessing. Escalated conversations are flagged clearly in your dashboard so nothing gets missed.",
  },
  {
    question: "Can it actually book appointments?",
    answer:
      "Yes — HIRA Calendar checks real availability and can book, reschedule, or cancel appointments as part of the conversation, right out of the box. You can optionally connect Google Calendar later if you want everything synced there too.",
  },
  {
    question: "Do I need a WhatsApp Business account already?",
    answer:
      "Yes. HIRA connects to a WhatsApp Business number you already have — it doesn't create one for you.",
  },
  {
    question: "Is my business's data separated from other businesses using HIRA?",
    answer:
      "Yes. Every business's conversations, customers, and knowledge base are isolated from every other business on the platform.",
  },
  {
    question: "What does HIRA cost?",
    answer:
      "Pricing isn't public yet. Sign up to get started, or reach out once you're in the dashboard.",
  },
];

export function Faq() {
  return (
    <section id="faq" className="scroll-mt-16 border-t border-white/[0.08] bg-[#09090d] py-24 sm:py-32">
      <Reveal className="mx-auto max-w-3xl px-4 sm:px-6">
        <div className="flex flex-col items-center text-center">
          <span className="inline-flex items-center gap-1.5 rounded-full border border-white/[0.08] bg-white/[0.03] px-3 py-1 text-xs font-semibold tracking-wider uppercase text-neutral-400">
            Answers & Clarity
          </span>
          <SectionHeader
            title="Frequently asked questions"
            className="mx-auto mt-4 max-w-2xl text-white"
          />
        </div>

        <div className="mt-14 divide-y divide-white/[0.08] border-y border-white/[0.08]">
          {FAQS.map((faq) => (
            <details
              key={faq.question}
              className="group py-5 transition-colors focus-within:bg-white/[0.01]"
            >
              <summary className="flex cursor-pointer list-none items-center justify-between gap-4 text-base font-semibold text-white marker:content-none transition-colors hover:text-brand focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand/40 rounded-sm">
                <span>{faq.question}</span>
                <span
                  aria-hidden="true"
                  className="flex size-6 shrink-0 items-center justify-center rounded-full border border-white/[0.1] bg-white/[0.04] text-sm text-neutral-400 transition-all duration-200 group-open:rotate-45 group-open:border-brand/40 group-open:text-brand"
                >
                  +
                </span>
              </summary>
              <p className="mt-3 text-sm leading-relaxed text-neutral-300 pr-10">
                {faq.answer}
              </p>
            </details>
          ))}
        </div>
      </Reveal>
    </section>
  );
}
