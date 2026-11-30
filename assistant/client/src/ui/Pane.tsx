import type { HTMLAttributes, ReactNode } from "react";

export function Pane({
  children,
  ...rest
}: HTMLAttributes<HTMLDivElement> & { children: ReactNode }) {
  return (
    <div className="lemo-pane" {...rest}>
      {children}
    </div>
  );
}
