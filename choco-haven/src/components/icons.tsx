import type { SVGProps } from "react";

type IconProps = SVGProps<SVGSVGElement> & { size?: number };

function Base({ size = 20, children, ...props }: IconProps) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" {...props}>
      {children}
    </svg>
  );
}

export const ArrowUpRight = (props: IconProps) => <Base {...props}><path d="M7 17 17 7M7 7h10v10" /></Base>;
export const ArrowRight = (props: IconProps) => <Base {...props}><path d="M5 12h14m-5-5 5 5-5 5" /></Base>;
export const ArrowLeft = (props: IconProps) => <Base {...props}><path d="M19 12H5m5 5-5-5 5-5" /></Base>;
export const ChevronLeft = (props: IconProps) => <Base {...props}><path d="m15 18-6-6 6-6" /></Base>;
export const ChevronRight = (props: IconProps) => <Base {...props}><path d="m9 18 6-6-6-6" /></Base>;
export const Close = (props: IconProps) => <Base {...props}><path d="m6 6 12 12M18 6 6 18" /></Base>;
export const MenuIcon = (props: IconProps) => <Base {...props}><path d="M4 7h16M4 12h16M4 17h16" /></Base>;
export const Search = (props: IconProps) => <Base {...props}><circle cx="11" cy="11" r="6.5" /><path d="m16 16 4 4" /></Base>;
export const Cube = (props: IconProps) => <Base {...props}><path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Z" /><path d="m4 7.5 8 4.5 8-4.5M12 12v9M8 5.2l8 4.5" /></Base>;
export const Phone = (props: IconProps) => <Base {...props}><path d="M7.2 3.5 10 8 7.8 9.8c1.1 2.5 3 4.4 5.5 5.5L15 13l4.5 2.8-.7 4c-.2 1-1 1.7-2 1.7C9.4 21.5 2.5 14.6 2.5 7.2c0-1 .7-1.8 1.7-2l3-.7Z" /></Base>;
export const WhatsApp = (props: IconProps) => <Base {...props}><path d="M20.5 11.7a8.5 8.5 0 0 1-12.6 7.4L3 20.5l1.4-4.7a8.5 8.5 0 1 1 16.1-4.1Z" /><path d="M8 7.5c.5-.5 1.2-.3 1.5.2l1 2c.2.4.1.8-.2 1.1l-.8.8c.8 1.8 2.1 3.1 3.9 3.9l.8-.8c.3-.3.7-.4 1.1-.2l2 1c.5.3.7 1 .2 1.5-1 1-2.3 1.3-3.7.9-3.2-.9-5.8-3.5-6.7-6.7-.4-1.4-.1-2.7.9-3.7Z" /></Base>;
export const RotateReset = (props: IconProps) => <Base {...props}><path d="M4 10a8 8 0 1 1 1.8 7M4 4v6h6" /></Base>;
export const RotateLeft = (props: IconProps) => <Base {...props}><path d="M5 8a8 8 0 1 1-1 7M5 3v5h5" /><path d="m9 12 3-3 3 3-3 3-3-3Z" /></Base>;
export const RotateRight = (props: IconProps) => <Base {...props}><path d="M19 8a8 8 0 1 0 1 7M19 3v5h-5" /><path d="m9 12 3-3 3 3-3 3-3-3Z" /></Base>;
export const ZoomIn = (props: IconProps) => <Base {...props}><circle cx="10.5" cy="10.5" r="6.5" /><path d="m15.5 15.5 4 4M10.5 7.5v6M7.5 10.5h6" /></Base>;
export const ZoomOut = (props: IconProps) => <Base {...props}><circle cx="10.5" cy="10.5" r="6.5" /><path d="m15.5 15.5 4 4M7.5 10.5h6" /></Base>;
export const Info = (props: IconProps) => <Base {...props}><circle cx="12" cy="12" r="9" /><path d="M12 11v6M12 7.5v.5" /></Base>;
export const Camera = (props: IconProps) => <Base {...props}><path d="M4 7h4l1.5-2h5L16 7h4v12H4V7Z" /><circle cx="12" cy="13" r="3.5" /></Base>;
export const Check = (props: IconProps) => <Base {...props}><path d="m5 12 4 4L19 6" /></Base>;
export const Instagram = (props: IconProps) => <Base {...props}><rect x="3.5" y="3.5" width="17" height="17" rx="4.5" /><circle cx="12" cy="12" r="3.6" /><path d="M17.2 6.8h.01" /></Base>;
