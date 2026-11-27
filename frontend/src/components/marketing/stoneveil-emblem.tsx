import React from "react";

export function StoneveilEmblem({
  className = "size-6",
  showGlow = false,
}: {
  className?: string;
  showGlow?: boolean;
}) {
  return (
    <div className={`relative inline-flex items-center justify-center shrink-0 ${className}`}>
      {showGlow && (
        <span
          className="absolute -inset-1 rounded-full bg-[#E72F13]/25 blur-sm"
          aria-hidden="true"
        />
      )}
      <svg
        viewBox="0 0 100 80"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
        className="w-full h-full drop-shadow-[0_2px_8px_rgba(231,47,19,0.25)]"
        aria-hidden="true"
      >
        {/* Facets */}
        <polygon
          points="12,70 38,70 30,36"
          fill="#1C1C22"
          stroke="#2D2D38"
          strokeWidth="0.75"
        />
        <polygon
          points="30,36 38,70 54,70 46,28"
          fill="#3D3D48"
          stroke="#4A4A56"
          strokeWidth="0.75"
        />
        <polygon
          points="46,28 38,70 54,70"
          fill="#E8E8EE"
          stroke="#D0D0D8"
          strokeWidth="0.75"
        />
        <polygon points="36,70 48,42 46,28" fill="#F4F4F8" />
        {/* Stoneveil Signature Red Facet */}
        <polygon
          points="46,28 54,70 78,70 60,38"
          fill="#E72F13"
          stroke="#B8220C"
          strokeWidth="0.75"
        />

        {/* The Precision Sword */}
        <g transform="rotate(-8 42 35)">
          <polygon
            points="42,4 44.5,7 42,10 39.5,7"
            fill="#F0F0F4"
            stroke="#121216"
            strokeWidth="1.2"
          />
          <rect
            x="41"
            y="9"
            width="2"
            height="6"
            fill="#D0D0D6"
            stroke="#121216"
            strokeWidth="0.8"
          />
          <polygon
            points="34,14 50,14 48.5,17 35.5,17"
            fill="#F4F4F8"
            stroke="#121216"
            strokeWidth="1.2"
          />
          <polygon
            points="40,17 42,17 42,48 40,40"
            fill="#FFFFFF"
            stroke="#121216"
            strokeWidth="1"
          />
          <polygon
            points="42,17 44,17 44,40 42,48"
            fill="#D4D4DC"
            stroke="#121216"
            strokeWidth="1"
          />
          <line
            x1="42"
            y1="17"
            x2="42"
            y2="48"
            stroke="#121216"
            strokeWidth="0.9"
          />
        </g>
      </svg>
    </div>
  );
}
