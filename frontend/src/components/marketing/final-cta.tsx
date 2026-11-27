"use client";

import { ArrowRight } from "lucide-react";
import Link from "next/link";
import { useState } from "react";
import type { CSSProperties } from "react";
import { Button } from "@/components/ui/button";
import { WorkingIndicator } from "@/components/ui/working-indicator";
import { Reveal } from "@/components/marketing/reveal";
import { StoneveilEmblem } from "@/components/marketing/stoneveil-emblem";

const workingIndicatorDarkOverride = {
  "--color-border": "rgb(255 255 255 / 0.2)",
  "--color-foreground": "rgb(255 255 255 / 0.9)",
} as CSSProperties;

export function FinalCta() {
  const [hovering, setHovering] = useState(false);

  return (
    <section className="relative overflow-hidden border-t border-white/[0.08] bg-[#060608] py-28 text-white sm:py-36 lg:py-44">
      {/* Horizon glow backdrop */}
      <div
        className="pointer-events-none absolute inset-x-0 bottom-0 h-[400px] bg-gradient-to-t from-brand/15 via-brand/5 to-transparent blur-3xl"
        aria-hidden="true"
      />
      <div
        className="pointer-events-none absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 opacity-5 scale-150 blur-sm"
        aria-hidden="true"
      >
        <StoneveilEmblem className="size-96" />
      </div>

      <Reveal className="relative mx-auto max-w-3xl px-4 text-center sm:px-6">
        <div className="inline-flex items-center gap-2 rounded-full border border-white/[0.1] bg-white/[0.04] px-3.5 py-1 text-xs font-semibold uppercase tracking-[0.2em] text-neutral-400">
          <span className="size-1.5 rounded-full bg-brand" />
          Start today
        </div>

        <h2 className="mt-8 text-balance text-4xl font-black tracking-tight sm:text-5xl lg:text-6xl">
          Never miss another message again
        </h2>

        <p className="mx-auto mt-6 max-w-lg text-pretty text-lg leading-relaxed text-neutral-300">
          Set up your knowledge base, connect WhatsApp, and test HIRA
          yourself — before a single customer sees a reply.
        </p>

        <div className="mt-12 flex flex-col items-center gap-4">
          <Button
            asChild
            size="xl"
            className="group relative overflow-hidden bg-brand px-8 py-6 text-base font-bold text-brand-foreground shadow-[0_0_30px_rgba(231,47,19,0.4)] transition-all hover:bg-brand/90 hover:shadow-[0_0_40px_rgba(231,47,19,0.6)] hover:scale-[1.02]"
            onMouseEnter={() => setHovering(true)}
            onMouseLeave={() => setHovering(false)}
            onFocus={() => setHovering(true)}
            onBlur={() => setHovering(false)}
          >
            <Link href="/sign-up">
              <span>Get started</span>
              <ArrowRight className="size-5 transition-transform group-hover:translate-x-1" aria-hidden="true" />
            </Link>
          </Button>

          <div style={workingIndicatorDarkOverride} className="w-28 pt-2">
            <WorkingIndicator state={hovering ? "working" : "idle"} label="Ready to start" />
          </div>
        </div>
      </Reveal>
    </section>
  );
}
