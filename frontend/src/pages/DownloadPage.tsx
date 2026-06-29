import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Download, RotateCcw, Edit3, Presentation as PresentationIcon } from 'lucide-react';
import StepIndicator from '../components/common/StepIndicator';
import { useGeneratorStore } from '../store/generatorStore';
import { api } from '../services/api';

export default function DownloadPage() {
  const navigate = useNavigate();
  const { 
    generationId,
    uploadMetadata,
    presetType,
    outline,
    reset,
    setCurrentStep
  } = useGeneratorStore();

  useEffect(() => {
    if (!generationId) {
      navigate('/generate');
    }
  }, [generationId, navigate]);

  const handleDownload = () => {
    if (!generationId) return;
    const url = api.getDownloadUrl(generationId);
    
    // Create an invisible anchor to trigger download
    const a = document.createElement('a');
    a.href = url;
    a.download = uploadMetadata ? `${uploadMetadata.fileName.split('.')[0]}_presentation.pptx` : 'presentation.pptx';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  };

  const handleStartOver = () => {
    reset();
    navigate('/generate');
  };
  
  const handleEditOutline = () => {
    setCurrentStep(2);
    navigate('/generate/outline');
  };

  if (!generationId) return null;

  return (
    <div className="max-w-4xl mx-auto flex flex-col items-center">
      <StepIndicator />
      
      <motion.div 
        initial={{ opacity: 0, scale: 0.95, y: 20 }}
        animate={{ opacity: 1, scale: 1, y: 0 }}
        transition={{ duration: 0.5, ease: "easeOut" }}
        className="w-full max-w-2xl bg-white border border-slate-200 rounded-3xl p-10 shadow-lg text-center"
      >
        <div className="w-24 h-24 mx-auto mb-6 rounded-2xl bg-emerald-50 flex items-center justify-center relative">
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2, type: "spring", stiffness: 200 }}
            className="absolute inset-0 rounded-2xl border-4 border-emerald-100"
          />
          <PresentationIcon className="w-12 h-12 text-emerald-500 z-10" />
        </div>
        
        <h2 className="text-3xl font-bold text-slate-800 mb-2">Success!</h2>
        <p className="text-slate-500 mb-8 max-w-md mx-auto">
          Your presentation has been generated successfully and is ready to download.
        </p>
        
        <div className="bg-slate-50 border border-slate-100 rounded-2xl p-6 mb-8 text-left grid grid-cols-2 gap-4">
          <div>
            <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-1">Source Document</p>
            <p className="text-sm font-medium text-slate-700 truncate" title={uploadMetadata?.fileName}>
              {uploadMetadata?.fileName || 'Unknown'}
            </p>
          </div>
          <div>
            <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-1">Preset</p>
            <p className="text-sm font-medium text-slate-700 capitalize">
              {presetType.replace('-', ' ')}
            </p>
          </div>
          <div>
            <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-1">Slides</p>
            <p className="text-sm font-medium text-slate-700">
              {outline.length} Slides
            </p>
          </div>
        </div>
        
        <div className="flex flex-col gap-4">
          <button
            onClick={handleDownload}
            className="flex items-center justify-center gap-3 w-full py-4 rounded-xl font-bold text-white shadow-xl shadow-gold-primary/30 bg-gradient-to-r from-[var(--color-gold-gradient-start)] to-[#d4bc5a] hover:opacity-90 transition-all transform hover:-translate-y-0.5 active:translate-y-0 text-lg"
          >
            <Download className="w-6 h-6" />
            Download .pptx
          </button>
          
          <div className="flex items-center justify-center gap-4 mt-2">
            <button
              onClick={handleEditOutline}
              className="flex items-center gap-2 px-6 py-2.5 text-slate-600 font-medium hover:text-slate-800 hover:bg-slate-100 rounded-lg transition-colors"
            >
              <Edit3 className="w-4 h-4" />
              Edit Outline & Retry
            </button>
            <button
              onClick={handleStartOver}
              className="flex items-center gap-2 px-6 py-2.5 text-slate-600 font-medium hover:text-slate-800 hover:bg-slate-100 rounded-lg transition-colors"
            >
              <RotateCcw className="w-4 h-4" />
              Start New
            </button>
          </div>
        </div>
      </motion.div>
    </div>
  );
}
