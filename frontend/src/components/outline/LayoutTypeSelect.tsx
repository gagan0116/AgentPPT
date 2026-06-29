import { 
  Type, 
  MinusSquare, 
  List, 
  Columns, 
  LayoutGrid, 
  Clock, 
  Image as ImageIcon, 
  Quote, 
  CheckSquare 
} from 'lucide-react';
import type { LayoutType } from '../../types';

interface LayoutTypeSelectProps {
  value: LayoutType;
  onChange: (value: LayoutType) => void;
}

const LAYOUT_OPTIONS: { value: LayoutType; label: string; icon: React.ReactNode }[] = [
  { value: 'title-slide', label: 'Title Slide', icon: <Type className="w-4 h-4" /> },
  { value: 'section-divider', label: 'Section Divider', icon: <MinusSquare className="w-4 h-4" /> },
  { value: 'bullets', label: 'Bullets', icon: <List className="w-4 h-4" /> },
  { value: 'two-column', label: 'Two Column', icon: <Columns className="w-4 h-4" /> },
  { value: 'stats-grid', label: 'Stats Grid', icon: <LayoutGrid className="w-4 h-4" /> },
  { value: 'timeline', label: 'Timeline', icon: <Clock className="w-4 h-4" /> },
  { value: 'image-with-text', label: 'Image + Text', icon: <ImageIcon className="w-4 h-4" /> },
  { value: 'quote', label: 'Quote', icon: <Quote className="w-4 h-4" /> },
  { value: 'summary', label: 'Summary', icon: <CheckSquare className="w-4 h-4" /> },
];

export default function LayoutTypeSelect({ value, onChange }: LayoutTypeSelectProps) {
  return (
    <div className="relative group">
      <select
        value={value}
        onChange={(e) => onChange(e.target.value as LayoutType)}
        className="appearance-none w-full pl-9 pr-8 py-2 bg-slate-50 border border-slate-200 rounded-lg text-sm font-medium text-slate-700 focus:outline-none focus:ring-2 focus:ring-[var(--color-gold-primary)] transition-all cursor-pointer hover:bg-slate-100"
      >
        {LAYOUT_OPTIONS.map((opt) => (
          <option key={opt.value} value={opt.value}>
            {opt.label}
          </option>
        ))}
      </select>
      <div className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400 pointer-events-none">
        {LAYOUT_OPTIONS.find(opt => opt.value === value)?.icon}
      </div>
      <div className="absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none">
        <svg className="w-4 h-4 text-slate-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
        </svg>
      </div>
    </div>
  );
}
