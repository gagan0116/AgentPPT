import { LayoutDashboard, History } from 'lucide-react';
import { NavLink } from 'react-router-dom';
import { cn } from '../../lib/utils';

export default function Sidebar() {
  return (
    <div className="w-64 flex-shrink-0 flex flex-col bg-[var(--color-sidebar-bg)] text-slate-300 transition-all duration-300 relative z-20">
      <div className="h-16 flex items-center px-6">
        <span className="text-xl font-bold tracking-widest text-slate-100 uppercase text-sm">Menu</span>
      </div>
      
      <nav className="flex-1 px-4 py-4 space-y-1">
        <NavLink
          to="/generate"
          className={({ isActive }) => cn(
            "flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-colors",
            isActive 
              ? "bg-slate-800 text-orange-500" 
              : "hover:bg-slate-800/50 hover:text-slate-100"
          )}
        >
          <LayoutDashboard className="h-5 w-5" />
          Generate
        </NavLink>
        
        <NavLink
          to="/history"
          className={({ isActive }) => cn(
            "flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-colors opacity-50 cursor-not-allowed",
            isActive 
              ? "bg-slate-800 text-orange-500" 
              : "hover:bg-slate-800/50 hover:text-slate-100"
          )}
          onClick={(e) => e.preventDefault()}
        >
          <History className="h-5 w-5" />
          History (Soon)
        </NavLink>
      </nav>
    </div>
  );
}
