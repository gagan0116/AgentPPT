import { Loader2 } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { useGeneratorStore } from '../../store/generatorStore';

export default function LoadingOverlay({ message = "Processing..." }: { message?: string }) {
  const isProcessing = useGeneratorStore(state => state.isProcessing);

  return (
    <AnimatePresence>
      {isProcessing && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 z-50 flex items-center justify-center bg-white/60 backdrop-blur-sm"
        >
          <div className="flex flex-col items-center p-8 bg-white rounded-2xl shadow-xl shadow-black/5 border border-slate-100">
            <Loader2 className="w-12 h-12 text-[var(--color-gold-primary)] animate-spin mb-4" />
            <h3 className="text-lg font-semibold text-slate-800">{message}</h3>
            <p className="text-sm text-slate-500 mt-2 text-center max-w-xs">
              This might take up to 30 seconds as AI analyzes your document.
            </p>
          </div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
