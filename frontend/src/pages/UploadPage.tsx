import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Settings, FileText } from 'lucide-react';
import StepIndicator from '../components/common/StepIndicator';
import FileDropZone from '../components/upload/FileDropZone';
import LoadingOverlay from '../components/common/LoadingOverlay';
import Toast, { type ToastType } from '../components/common/Toast';
import { useGeneratorStore } from '../store/generatorStore';
import { api } from '../services/api';
import { cn } from '../lib/utils';

export default function UploadPage() {
  const navigate = useNavigate();
  const [file, setFile] = useState<File | null>(null);
  const [fileError, setFileError] = useState<string | null>(null);
  const [toast, setToast] = useState<{ show: boolean, message: string, type: ToastType }>({ show: false, message: '', type: 'success' });
  
  const { 
    setDocumentData, 
    setOutline, 
    setProcessing, 
    setCurrentStep, 
    presetType, 
    customInstructions,
    setCustomInstructions
  } = useGeneratorStore();

  const handleFileSelect = (selectedFile: File | null) => {
    setFileError(null);
    if (selectedFile) {
      const ext = selectedFile.name.split('.').pop()?.toLowerCase();
      if (!['txt', 'md', 'pdf', 'docx'].includes(ext || '')) {
        setFileError('Unsupported file type. Please upload a TXT, MD, PDF, or DOCX file.');
        return;
      }
      if (selectedFile.size > 10 * 1024 * 1024) {
        setFileError('File too large. Maximum size is 10MB.');
        return;
      }
    }
    setFile(selectedFile);
  };

  const handleGenerate = async () => {
    if (!file) return;
    
    setProcessing(true);
    try {
      // Step 1: Upload
      const uploadRes = await api.uploadDocument(file);
      setDocumentData(uploadRes.documentId, uploadRes.metadata);
      
      // Step 2: Generate Outline
      const outlineRes = await api.generateOutline(uploadRes.documentId, presetType, customInstructions);
      
      // Add client-side IDs for dnd-kit
      const outlineWithIds = outlineRes.outline.map(slide => ({
        ...slide,
        id: `slide-${slide.slideNumber}-${Date.now()}`
      }));
      
      setOutline(outlineWithIds);
      setCurrentStep(2);
      navigate('/generate/outline');
      
    } catch (error: any) {
      console.error('Error generating outline:', error);
      setToast({
        show: true,
        message: error.response?.data?.detail || 'An error occurred while analyzing the document.',
        type: 'error'
      });
    } finally {
      setProcessing(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto flex flex-col items-center">
      <StepIndicator />
      
      <div className="w-full bg-white/80 backdrop-blur-xl border border-slate-200 rounded-3xl p-8 shadow-sm">
        <h2 className="text-2xl font-bold text-slate-800 mb-6 text-center">Upload Source Document</h2>
        
        <div className="mb-8">
          <FileDropZone 
            selectedFile={file} 
            onFileSelect={handleFileSelect} 
            error={fileError} 
          />
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
          {/* Preset Selector */}
          <div className="bg-slate-50 border border-slate-200 rounded-2xl p-5">
            <div className="flex items-center gap-2 mb-4">
              <Settings className="w-5 h-5 text-slate-500" />
              <h3 className="font-semibold text-slate-700">Presentation Type</h3>
            </div>
            
            <div className={cn(
              "p-4 rounded-xl border-2 transition-all cursor-pointer",
              "border-[var(--color-gold-primary)] bg-white shadow-sm" // Hardcoded active state for MVP
            )}>
              <div className="flex justify-between items-center mb-1">
                <span className="font-semibold text-slate-800">Project Proposal</span>
                <div className="w-4 h-4 rounded-full bg-[var(--color-gold-primary)] border border-white outline outline-2 outline-[var(--color-gold-primary)]" />
              </div>
              <p className="text-sm text-slate-500">Structured layout for initiatives, technical pitches, and timelines.</p>
            </div>
          </div>

          {/* Custom Instructions */}
          <div className="bg-slate-50 border border-slate-200 rounded-2xl p-5">
            <div className="flex items-center gap-2 mb-4">
              <FileText className="w-5 h-5 text-slate-500" />
              <h3 className="font-semibold text-slate-700">Custom Instructions (Optional)</h3>
            </div>
            <textarea
              value={customInstructions}
              onChange={(e) => setCustomInstructions(e.target.value)}
              placeholder="E.g., 'Focus heavily on the Q3 metrics', 'Skip the team slide'"
              className="w-full h-24 p-3 rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-[var(--color-gold-primary)] resize-none text-sm text-slate-700 bg-white"
            />
          </div>
        </div>

        <div className="flex justify-center">
          <button
            onClick={handleGenerate}
            disabled={!file}
            className={cn(
              "px-8 py-3 rounded-xl font-semibold text-white shadow-lg shadow-gold-primary/30 transition-all transform hover:-translate-y-0.5 active:translate-y-0",
              !file 
                ? "bg-slate-300 text-slate-500 shadow-none cursor-not-allowed hover:transform-none" 
                : "bg-gradient-to-r from-[var(--color-gold-gradient-start)] to-[#d4bc5a] hover:opacity-90"
            )}
          >
            Analyze Document
          </button>
        </div>
      </div>

      <LoadingOverlay message="Analyzing document and generating outline..." />
      <Toast 
        show={toast.show} 
        message={toast.message} 
        type={toast.type} 
        onClose={() => setToast(prev => ({ ...prev, show: false }))} 
      />
    </div>
  );
}
