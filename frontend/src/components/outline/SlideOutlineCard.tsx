import { useSortable } from '@dnd-kit/sortable';
import { CSS } from '@dnd-kit/utilities';
import { GripVertical, Trash2 } from 'lucide-react';
import type { SlideOutline, LayoutType } from '../../types';
import LayoutTypeSelect from './LayoutTypeSelect';
import { cn } from '../../lib/utils';

interface SlideOutlineCardProps {
  slide: SlideOutline;
  onUpdate: (id: string, updates: Partial<SlideOutline>) => void;
  onDelete: (id: string) => void;
}

export default function SlideOutlineCard({ slide, onUpdate, onDelete }: SlideOutlineCardProps) {
  const {
    attributes,
    listeners,
    setNodeRef,
    transform,
    transition,
    isDragging,
  } = useSortable({ id: slide.id });

  const style = {
    transform: CSS.Transform.toString(transform),
    transition,
  };

  return (
    <div
      ref={setNodeRef}
      style={style}
      className={cn(
        "group relative flex gap-4 p-4 bg-white border rounded-xl shadow-sm transition-all",
        isDragging ? "opacity-50 z-50 shadow-lg border-[var(--color-gold-primary)]" : "border-slate-200 hover:border-slate-300 hover:shadow-md"
      )}
    >
      {/* Drag Handle */}
      <div
        {...attributes}
        {...listeners}
        className="flex items-center justify-center w-8 cursor-grab active:cursor-grabbing text-slate-400 hover:text-slate-600"
      >
        <GripVertical className="w-5 h-5" />
      </div>

      <div className="flex-1 flex flex-col gap-3">
        {/* Header Row */}
        <div className="flex items-center gap-3">
          <div className="flex items-center justify-center w-8 h-8 rounded-lg bg-slate-100 text-slate-600 font-semibold text-sm">
            {slide.slideNumber}
          </div>
          
          <input
            type="text"
            value={slide.title}
            onChange={(e) => onUpdate(slide.id, { title: e.target.value })}
            className="flex-1 bg-transparent border-none text-lg font-semibold text-slate-800 focus:outline-none focus:ring-0 px-1 placeholder-slate-400"
            placeholder="Slide Title"
          />
          
          <div className="w-48">
            <LayoutTypeSelect
              value={slide.layoutType}
              onChange={(value) => onUpdate(slide.id, { layoutType: value })}
            />
          </div>
        </div>

        {/* Content Notes */}
        <div className="pl-11">
          <textarea
            value={slide.contentNotes}
            onChange={(e) => onUpdate(slide.id, { contentNotes: e.target.value })}
            placeholder="Key points, facts, or instructions for this slide..."
            className="w-full h-20 p-3 bg-slate-50 border border-slate-200 rounded-lg text-sm text-slate-600 focus:outline-none focus:ring-2 focus:ring-[var(--color-gold-primary)] focus:bg-white transition-all resize-none"
          />
        </div>
      </div>

      {/* Delete Button */}
      <button
        onClick={() => onDelete(slide.id)}
        className="absolute -right-3 -top-3 p-2 bg-white border border-slate-200 rounded-full text-slate-400 hover:text-red-500 hover:bg-red-50 hover:border-red-200 opacity-0 group-hover:opacity-100 transition-all shadow-sm"
      >
        <Trash2 className="w-4 h-4" />
      </button>
    </div>
  );
}
