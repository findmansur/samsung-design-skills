import React, { useEffect, useState } from 'react';

export function FocusBlock({ children, className = '' }: { children: React.ReactNode; className?: string }) {
  return (
    <section
      className={`oui-card rounded-[var(--oui-radius-card)] bg-[var(--oui-surface)] shadow-[var(--oui-shadow-card)] overflow-hidden ${className}`}
    >
      {children}
    </section>
  );
}

export function ListRow({
  title,
  subtitle,
  leading,
  trailing,
  onClick,
  showDivider = false,
}: {
  title: string;
  subtitle?: string;
  leading?: React.ReactNode;
  trailing?: React.ReactNode;
  onClick?: () => void;
  showDivider?: boolean;
}) {
  return (
    <>
      {showDivider && (
        <div
          className={
            leading
              ? 'h-px bg-[var(--oui-divider)] ms-[calc(var(--oui-card-padding-x)+3.25rem)] me-[var(--oui-card-padding-x)]'
              : 'h-px bg-[var(--oui-divider)] mx-[var(--oui-card-padding-x)]'
          }
        />
      )}
      <div
        role={onClick ? 'button' : undefined}
        tabIndex={onClick ? 0 : undefined}
        onClick={onClick}
        className="oui-row min-h-[56px] px-[var(--oui-card-padding-x)] py-3.5 flex items-center justify-between gap-4 active:bg-[var(--oui-surface-pressed)] transition-transform duration-150 active:scale-[0.99] cursor-pointer"
      >
        <div className="flex items-center gap-3.5 min-w-0 flex-1">
          {leading}
          <div className="min-w-0 flex-1">
            <div className="oui-row-title text-[1.0625rem] font-medium text-[var(--oui-text-primary)] leading-[1.35]">
              {title}
            </div>
            {subtitle && (
              <div className="text-[0.8125rem] text-[var(--oui-text-secondary)] mt-0.5 leading-[1.4]">
                {subtitle}
              </div>
            )}
          </div>
        </div>
        {trailing}
      </div>
    </>
  );
}

export function SwitchBar({
  label,
  checked,
  onChange,
}: {
  label: string;
  checked: boolean;
  onChange: (next: boolean) => void;
}) {
  return (
    <button
      type="button"
      role="switch"
      aria-checked={checked}
      onClick={() => onChange(!checked)}
      className={`w-full min-h-[60px] px-6 py-3.5 rounded-full flex items-center justify-between transition-colors ${
        checked
          ? 'bg-[var(--oui-primary-tint)] text-[var(--oui-primary-action)]'
          : 'bg-[var(--oui-surface-nested)] text-[var(--oui-text-primary)]'
      }`}
    >
      <span className="text-[1.0625rem] font-semibold">{label}</span>
      <span
        className={`w-[46px] h-[26px] rounded-full p-[3px] transition-colors flex items-center ${
          checked ? 'bg-[var(--oui-primary-action)] justify-end' : 'bg-[var(--oui-text-disabled)] justify-start'
        }`}
      >
        <span className="w-5 h-5 rounded-full bg-white shadow-sm" />
      </span>
    </button>
  );
}

export function FloatingTabBar({
  tabs,
  activeId,
  onSelect,
}: {
  tabs: Array<{ id: string; label: string; icon: React.ReactNode }>;
  activeId: string;
  onSelect: (id: string) => void;
}) {
  const [imeOpen, setImeOpen] = useState(false);

  useEffect(() => {
    const vv = window.visualViewport;
    if (!vv) return;
    const onResize = () => setImeOpen(window.innerHeight - vv.height > 150);
    vv.addEventListener('resize', onResize);
    return () => vv.removeEventListener('resize', onResize);
  }, []);

  if (imeOpen) return null;

  return (
    <nav
      role="tablist"
      aria-label="Main navigation"
      className="fixed left-6 right-6 bottom-[calc(12px+env(safe-area-inset-bottom))] max-w-[440px] mx-auto h-16 p-1.5 rounded-full bg-[var(--oui-glass-bg)] border border-[var(--oui-glass-border)] shadow-[var(--oui-shadow-floating)] backdrop-blur-xl grid gap-1 z-40"
      style={{ gridTemplateColumns: `repeat(${Math.min(tabs.length, 5)}, 1fr)` }}
    >
      {tabs.slice(0, 5).map((t) => {
        const active = t.id === activeId;
        return (
          <button
            key={t.id}
            role="tab"
            type="button"
            aria-selected={active}
            onClick={() => onSelect(t.id)}
            className={`min-h-[48px] rounded-full flex flex-col items-center justify-center gap-0.5 text-xs transition-all ${
              active
                ? 'bg-[var(--oui-glass-pill-active)] text-[var(--oui-primary-action)] font-semibold'
                : 'text-[var(--oui-text-secondary)] font-medium'
            }`}
          >
            {t.icon}
            <span>{t.label}</span>
          </button>
        );
      })}
    </nav>
  );
}

export function BottomDialog({
  open,
  title,
  body,
  confirmLabel = 'Confirm',
  cancelLabel = 'Cancel',
  destructive = false,
  onConfirm,
  onCancel,
}: {
  open: boolean;
  title: string;
  body: string;
  confirmLabel?: string;
  cancelLabel?: string;
  destructive?: boolean;
  onConfirm: () => void;
  onCancel: () => void;
}) {
  if (!open) return null;
  return (
    <div
      role="dialog"
      aria-modal="true"
      className="fixed inset-0 z-50 bg-[var(--oui-scrim)] flex items-end sm:items-center justify-center p-4 pb-[calc(16px+env(safe-area-inset-bottom))]"
    >
      <div className="oui-dialog w-full max-w-[420px] rounded-[var(--oui-radius-dialog)] bg-[var(--oui-surface-elevated)] p-6 shadow-[var(--oui-shadow-dialog)]">
        <h2 className="text-[1.1875rem] font-semibold text-[var(--oui-text-primary)] mb-2">{title}</h2>
        <p className="text-[0.9375rem] text-[var(--oui-text-secondary)] mb-5 leading-[1.45]">{body}</p>
        <div className="oui-dialog-actions">
          <button
            type="button"
            onClick={onCancel}
            className="min-h-[48px] rounded-full bg-[var(--oui-surface-nested)] text-[var(--oui-text-primary)] font-semibold text-[0.9375rem]"
          >
            {cancelLabel}
          </button>
          <button
            type="button"
            onClick={onConfirm}
            className={`min-h-[48px] rounded-full text-white font-semibold text-[0.9375rem] ${
              destructive ? 'bg-[var(--oui-danger)]' : 'bg-[var(--oui-primary-action)]'
            }`}
          >
            {confirmLabel}
          </button>
        </div>
      </div>
    </div>
  );
}

export function NowBar({
  badge,
  title,
  status,
  action,
}: {
  badge: React.ReactNode;
  title: string;
  status: string;
  action?: React.ReactNode;
}) {
  return (
    <div
      role="region"
      aria-label={title}
      className="min-h-[54px] w-full max-w-[440px] px-3 py-2 rounded-full bg-[var(--oui-nowbar-bg)] border border-[var(--oui-glass-border)] shadow-[var(--oui-shadow-floating)] backdrop-blur-xl flex items-center justify-between gap-3"
    >
      <div className="flex items-center gap-2.5 min-w-0">
        {badge}
        <div className="min-w-0">
          <div className="text-sm font-semibold text-[var(--oui-text-primary)] truncate">{title}</div>
          <div className="text-xs text-[var(--oui-text-secondary)] truncate">{status}</div>
        </div>
      </div>
      {action}
    </div>
  );
}

export function WheelPicker({
  options,
  value,
  onChange,
}: {
  options: string[];
  value: string;
  onChange: (next: string) => void;
}) {
  const idx = Math.max(0, options.indexOf(value));
  const prev = options[idx - 1] ?? '';
  const next = options[idx + 1] ?? '';
  return (
    <div className="relative rounded-2xl bg-[var(--oui-surface-nested)] py-3 px-4 select-none text-center tabular-nums">
      <div className="absolute inset-x-3 top-1/2 -translate-y-1/2 h-12 rounded-[14px] bg-[var(--oui-primary-tint)] pointer-events-none" />
      <button
        type="button"
        disabled={!prev}
        onClick={() => prev && onChange(prev)}
        className="w-full min-h-[44px] text-base text-[var(--oui-text-secondary)] disabled:opacity-0"
      >
        {prev || '·'}
      </button>
      <div className="min-h-[48px] flex items-center justify-center text-2xl font-semibold text-[var(--oui-text-primary)] relative z-10">
        {value}
      </div>
      <button
        type="button"
        disabled={!next}
        onClick={() => next && onChange(next)}
        className="w-full min-h-[44px] text-base text-[var(--oui-text-secondary)] disabled:opacity-0"
      >
        {next || '·'}
      </button>
    </div>
  );
}
