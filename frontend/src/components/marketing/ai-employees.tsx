"use client";

import { MessageSquare, Sparkles } from "lucide-react";
import { useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Card } from "@/components/ui/card";
import { WorkingIndicator } from "@/components/ui/working-indicator";
import { Reveal } from "@/components/marketing/reveal";

const FUTURE_ROLES = ["Sales follow-up", "Support", "Scheduling"];

export function AiEmployees() {
  const [hovering, setHovering] = useState(false);

  return (
    <section className="border-t border-white/[0.08] bg-[#08080b] py-14 sm:py-16">
      <Reveal className="mx-auto max-w-6xl px-4 sm:px-6">
        <h2 className="sr-only">AI employees, not just automations</h2>

        <Card
          className="group relative mx-auto flex max-w-3xl flex-col items-center gap-6 overflow-hidden rounded-2xl border-white/[0.08] bg-white/[0.02] p-6 text-center backdrop-blur-xl transition-all duration-300 hover:border-white/[0.2] hover:bg-white/[0.04] sm:flex-row sm:p-8 sm:text-left"
          onMouseEnter={() => setHovering(true)}
          onMouseLeave={() => setHovering(false)}
          onFocus={() => setHovering(true)}
          onBlur={() => setHovering(false)}
        >
          {/* Subtle top edge specular highlight */}
          <div
            className="absolute inset-x-0 top-0 h-px bg-gradient-to-r from-transparent via-brand/40 to-transparent opacity-0 transition-opacity duration-300 group-hover:opacity-100"
            aria-hidden="true"
          />

          <div className="relative flex size-14 shrink-0 items-center justify-center rounded-2xl border border-white/[0.1] bg-white/[0.04] text-white shadow-[0_0_20px_rgba(231,47,19,0.2)]">
            <MessageSquare className="size-6 text-brand" aria-hidden="true" />
            <span className="absolute -bottom-1 -right-1 flex size-3">
              <span className="animate-ping absolute inline-flex size-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex size-3 rounded-full bg-emerald-500"></span>
            </span>
          </div>

          <div className="flex-1">
            <div className="flex flex-wrap items-center justify-center gap-2.5 sm:justify-start">
              <h3 className="text-lg font-bold text-white">The Receptionist</h3>
              <Badge variant="success" className="bg-emerald-500/10 text-emerald-400 border-emerald-500/20">
                Available now
              </Badge>
            </div>

            <p className="mt-2 text-sm leading-relaxed text-neutral-300">
              Answers customer questions, books appointments, and escalates what
              it can&apos;t handle — live today, working inside your WhatsApp and Instagram.
            </p>

            <div className="mt-3.5 flex flex-wrap items-center justify-center gap-2 text-xs text-neutral-400 sm:justify-start">
              <span className="font-medium text-neutral-400">Next on the roadmap:</span>
              {FUTURE_ROLES.map((role) => (
                <Badge
                  key={role}
                  variant="outline"
                  className="border-white/[0.1] bg-white/[0.03] text-neutral-300 hover:border-white/[0.2]"
                >
                  <Sparkles className="mr-1 size-2.5 text-neutral-400" />
                  {role}
                </Badge>
              ))}
            </div>

            <WorkingIndicator
              state={hovering ? "working" : "idle"}
              label="The Receptionist"
              className="mt-4"
            />
          </div>
        </Card>
      </Reveal>
    </section>
  );
}
