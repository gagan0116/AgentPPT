import { Presentation } from 'lucide-react';
import { cn } from '../../lib/utils';

export default function Header() {
  return (
    <header className={cn(
      "h-16 flex-shrink-0 flex items-center justify-between px-6 z-20 relative",
      "bg-[var(--color-glass-bg)] backdrop-blur-md border-b border-[var(--color-white-border)]"
    )}>
      <div className="flex items-center gap-2 text-slate-800">
        <Presentation className="h-6 w-6 text-[#CBB355]" />
        <h1 className="text-xl font-semibold tracking-tight">PPT Generator</h1>
      </div>
    </header>
  );
}
