import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  DndContext, 
  closestCenter,
  KeyboardSensor,
  PointerSensor,
  useSensor,
  useSensors,
  type DragEndEvent
} from '@dnd-kit/core';
import {
  arrayMove,
  SortableContext,
  sortableKeyboardCoordinates,
  verticalListSortingStrategy,
} from '@dnd-kit/sortable';
import { Plus, Play, FileText, ArrowLeft } from 'lucide-react';
import StepIndicator from '../components/common/StepIndicator';
import SlideOutlineCard from '../components/outline/SlideOutlineCard';
import LoadingOverlay from '../components/common/LoadingOverlay';
import Toast, { type ToastType } from '../components/common/Toast';
import { useGeneratorStore } from '../store/generatorStore';
import { api } from '../services/api';
import { cn } from '../lib/utils';

export default function OutlinePage() {
  const navigate = useNavigate();
  const [toast, setToast] = useState<{ show: boolean, message: string, type: ToastType }>({ show: false, message: '', type: 'success' });
  
  const { 
    documentId,
    uploadMetadata,
    presetType,
    outline,
    updateSlide,
    deleteSlide,
    addSlide,
    reorderSlides,
    setGenerationId,
    setProcessing,
    setCurrentStep
  } = useGeneratorStore();

  useEffect(() => {
    if (!documentId || outline.length === 0) {
      navigate('/generate');
    }
  }, [documentId, outline.length, navigate]);

  const sensors = useSensors(
    useSensor(PointerSensor, { activationConstraint: { distance: 5 } }),
    useSensor(KeyboardSensor, { coordinateGetter: sortableKeyboardCoordinates })
  );

  const handleDragEnd = (event: DragEndEvent) => {
    const { active, over } = event;
    if (over && active.id !== over.id) {
      const oldIndex = outline.findIndex((s) => s.id === active.id);
      const newIndex = outline.findIndex((s) => s.id === over.id);
      reorderSlides(oldIndex, newIndex);
    }
  };

  const handleGenerate = async () => {
    if (!documentId || outline.length === 0) return;
    
    setProcessing(true);
    try {
      const res = await api.generatePresentation(documentId, outline);
      setGenerationId(res.generationId);
      setCurrentStep(3);
      navigate('/generate/done');
    } catch (error: any) {
      console.error('Error generating presentation:', error);
      setToast({
        show: true,
        message: error.response?.data?.detail || 'An error occurred while generating the slides.',
        type: 'error'
      });
    } finally {
      setProcessing(false);
    }
  };

  if (!documentId) return null;

  return (
    <div className="max-w-4xl mx-auto flex flex-col">
      <StepIndicator />
      
      {/* Header Info */}
      <div className="flex items-center justify-between mb-6">
        <div>
          <button 
            onClick={() => { setCurrentStep(1); navigate('/generate'); }}
            className="flex items-center gap-2 text-sm text-slate-500 hover:text-slate-800 mb-2 transition-colors"
          >
            <ArrowLeft className="w-4 h-4" /> Back to Upload
          </button>
          <h2 className="text-2xl font-bold text-slate-800 flex items-center gap-3">
            Review Outline
            <span className="px-3 py-1 rounded-full bg-orange-100 text-orange-600 text-xs font-semibold uppercase tracking-wider">
              {presetType.replace('-', ' ')}
            </span>
          </h2>
        </div>
        
        {uploadMetadata && (
          <div className="flex items-center gap-4 bg-white px-4 py-2 rounded-lg border border-slate-200 shadow-sm">
            <FileText className="w-5 h-5 text-slate-400" />
            <div className="text-right">
              <p className="text-sm font-semibold text-slate-700 max-w-[150px] truncate" title={uploadMetadata.fileName}>
                {uploadMetadata.fileName}
              </p>
              <p className="text-xs text-slate-500">
                {uploadMetadata.wordCount.toLocaleString()} words
              </p>
            </div>
          </div>
        )}
      </div>

      {/* Editor Area */}
      <div className="bg-white/50 backdrop-blur-md border border-slate-200 rounded-3xl p-6 shadow-sm mb-24">
        <DndContext 
          sensors={sensors}
          collisionDetection={closestCenter}
          onDragEnd={handleDragEnd}
        >
          <SortableContext 
            items={outline.map(s => s.id)}
            strategy={verticalListSortingStrategy}
          >
            <div className="flex flex-col gap-4">
              {outline.map((slide) => (
                <SlideOutlineCard
                  key={slide.id}
                  slide={slide}
                  onUpdate={updateSlide}
                  onDelete={deleteSlide}
                />
              ))}
            </div>
          </SortableContext>
        </DndContext>
        
        <div className="mt-6 flex justify-center">
          <button
            onClick={addSlide}
            className="flex items-center gap-2 px-6 py-2.5 bg-slate-100 hover:bg-slate-200 text-slate-700 font-medium rounded-xl transition-colors border border-slate-200"
          >
            <Plus className="w-5 h-5" />
            Add Slide
          </button>
        </div>
      </div>

      {/* Bottom Action Bar */}
      <div className="fixed bottom-0 left-0 right-0 p-4 bg-white/80 backdrop-blur-xl border-t border-slate-200 shadow-[0_-10px_40px_-10px_rgba(0,0,0,0.1)] z-40 lg:left-64">
        <div className="max-w-4xl mx-auto flex items-center justify-between">
          <div className="text-slate-600 font-medium">
            <span className="text-[var(--color-gold-text)] font-bold">{outline.length}</span> slides total
          </div>
          
          <button
            onClick={handleGenerate}
            disabled={outline.length === 0}
            className={cn(
              "flex items-center gap-2 px-8 py-3 rounded-xl font-semibold text-white shadow-lg transition-all transform hover:-translate-y-0.5 active:translate-y-0",
              outline.length === 0
                ? "bg-slate-300 text-slate-500 shadow-none cursor-not-allowed hover:transform-none"
                : "bg-gradient-to-r from-[var(--color-gold-gradient-start)] to-[#d4bc5a] hover:opacity-90 shadow-gold-primary/30"
            )}
          >
            Generate Presentation
            <Play className="w-5 h-5 fill-current" />
          </button>
        </div>
      </div>

      <LoadingOverlay message="AI is writing slide content and rendering your presentation..." />
      <Toast 
        show={toast.show} 
        message={toast.message} 
        type={toast.type} 
        onClose={() => setToast(prev => ({ ...prev, show: false }))} 
      />
    </div>
  );
}
