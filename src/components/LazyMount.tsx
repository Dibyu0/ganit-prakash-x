import React, { useEffect, useRef, useState } from 'react';

interface Props {
  id?: string;
  minHeight?: number;
  force?: boolean;
  className?: string;
  children: React.ReactNode;
}

/**
 * Mounts heavy children (KaTeX + SVG diagrams) only when they approach the viewport.
 * Keeps long chapters (100+ cards) smooth on tablets.
 */
export const LazyMount: React.FC<Props> = ({ id, minHeight = 420, force = false, className = '', children }) => {
  const ref = useRef<HTMLDivElement>(null);
  const [visible, setVisible] = useState(force);

  useEffect(() => {
    if (force) setVisible(true);
  }, [force]);

  useEffect(() => {
    if (visible) return;
    const el = ref.current;
    if (!el || typeof IntersectionObserver === 'undefined') {
      setVisible(true);
      return;
    }
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          setVisible(true);
          io.disconnect();
        }
      },
      { rootMargin: '1400px 0px' }
    );
    io.observe(el);
    return () => io.disconnect();
  }, [visible]);

  return (
    <div id={id} ref={ref} className={`scroll-mt-36 ${className}`} style={visible ? undefined : { minHeight }}>
      {visible ? (
        children
      ) : (
        <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] h-full" style={{ minHeight }} />
      )}
    </div>
  );
};
