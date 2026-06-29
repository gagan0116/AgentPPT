import { Check } from 'lucide-react';
import { cn } from '../../lib/utils';
import { useGeneratorStore } from '../../store/generatorStore';

const STEPS = [
  { num: 1, label: 'Upload Document' },
  { num: 2, label: 'Review Outline' },
  { num: 3, label: 'Download PPT' },
];

export default function StepIndicator() {
  const currentStep = useGeneratorStore(state => state.currentStep);

  return (
    <div className="flex items-center justify-center w-full max-w-3xl mx-auto mb-10">
      {STEPS.map((step, index) => {
        const isCompleted = currentStep > step.num;
        const isCurrent = currentStep === step.num;
        
        return (
          <div key={step.num} className="flex items-center">
            <div className="flex flex-col items-center relative">
              <div 
                className={cn(
                  "w-10 h-10 rounded-full flex items-center justify-center text-sm font-semibold transition-all duration-300 z-10",
                  isCompleted ? "bg-[var(--color-gold-primary)] text-white shadow-md shadow-gold-primary/20" : 
                  isCurrent ? "bg-white border-2 border-[var(--color-gold-primary)] text-[var(--color-gold-text)] shadow-md" : 
                  "bg-slate-100 text-slate-400"
                )}
              >
                {isCompleted ? <Check className="w-5 h-5" /> : step.num}
              </div>
              <span 
                className={cn(
                  "absolute -bottom-6 text-xs font-medium whitespace-nowrap transition-colors",
                  isCurrent ? "text-slate-900 font-semibold" : 
                  isCompleted ? "text-slate-600" : "text-slate-400"
                )}
              >
                {step.label}
              </span>
            </div>
            
            {index < STEPS.length - 1 && (
              <div className="w-24 sm:w-32 h-1 mx-2 rounded-full bg-slate-100 overflow-hidden relative">
                <div 
                  className="absolute top-0 left-0 h-full bg-[var(--color-gold-primary)] transition-all duration-500 ease-out"
                  style={{ width: isCompleted ? '100%' : '0%' }}
                />
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}
