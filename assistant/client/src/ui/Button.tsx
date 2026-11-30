import type { ButtonHTMLAttributes, ReactNode } from "react";

type Variant = "primary" | "secondary" | "ghost" | "danger";

const variantClass: Record<Variant, string> = {
  primary: "lemo-btn lemo-btn-primary",
  secondary: "lemo-btn",
  ghost: "lemo-btn",
  danger: "lemo-btn",
};

export function Button({
  variant = "secondary",
  children,
  ...rest
}: ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: Variant;
  children: ReactNode;
}) {
  return (
    <button type="button" className={variantClass[variant]} {...rest}>
      {children}
    </button>
  );
}
