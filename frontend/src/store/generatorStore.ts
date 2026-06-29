import { create } from 'zustand';
import type { SlideOutline, UploadMetadata } from '../types';

interface GeneratorState {
  // Upload Step
  documentId: string | null;
  uploadMetadata: UploadMetadata | null;
  presetType: string;
  customInstructions: string;
  
  // Outline Step
  outline: SlideOutline[];
  
  // Generate Step
  generationId: string | null;
  
  // Global State
  isProcessing: boolean;
  currentStep: 1 | 2 | 3;
  
  // Actions
  setDocumentData: (id: string, metadata: UploadMetadata) => void;
  setPresetType: (type: string) => void;
  setCustomInstructions: (instructions: string) => void;
  setOutline: (outline: SlideOutline[]) => void;
  updateSlide: (id: string, updates: Partial<SlideOutline>) => void;
  reorderSlides: (startIndex: number, endIndex: number) => void;
  deleteSlide: (id: string) => void;
  addSlide: () => void;
  setGenerationId: (id: string) => void;
  setProcessing: (status: boolean) => void;
  setCurrentStep: (step: 1 | 2 | 3) => void;
  reset: () => void;
}

export const useGeneratorStore = create<GeneratorState>((set) => ({
  documentId: null,
  uploadMetadata: null,
  presetType: 'project-proposal',
  customInstructions: '',
  outline: [],
  generationId: null,
  isProcessing: false,
  currentStep: 1,

  setDocumentData: (id, metadata) => set({ documentId: id, uploadMetadata: metadata }),
  setPresetType: (type) => set({ presetType: type }),
  setCustomInstructions: (instructions) => set({ customInstructions: instructions }),
  setOutline: (outline) => set({ outline }),
  
  updateSlide: (id, updates) => set((state) => ({
    outline: state.outline.map(slide => 
      slide.id === id ? { ...slide, ...updates } : slide
    )
  })),
  
  reorderSlides: (startIndex, endIndex) => set((state) => {
    const newOutline = Array.from(state.outline);
    const [removed] = newOutline.splice(startIndex, 1);
    newOutline.splice(endIndex, 0, removed);
    // Update slide numbers
    return {
      outline: newOutline.map((slide, index) => ({
        ...slide,
        slideNumber: index + 1
      }))
    };
  }),
  
  deleteSlide: (id) => set((state) => {
    const newOutline = state.outline.filter(slide => slide.id !== id);
    return {
      outline: newOutline.map((slide, index) => ({
        ...slide,
        slideNumber: index + 1
      }))
    };
  }),
  
  addSlide: () => set((state) => {
    const newNumber = state.outline.length + 1;
    const newSlide: SlideOutline = {
      id: `new-${Date.now()}`,
      slideNumber: newNumber,
      title: 'New Slide',
      layoutType: 'bullets',
      contentNotes: ''
    };
    return { outline: [...state.outline, newSlide] };
  }),
  
  setGenerationId: (id) => set({ generationId: id }),
  setProcessing: (status) => set({ isProcessing: status }),
  setCurrentStep: (step) => set({ currentStep: step }),
  
  reset: () => set({
    documentId: null,
    uploadMetadata: null,
    presetType: 'project-proposal',
    customInstructions: '',
    outline: [],
    generationId: null,
    isProcessing: false,
    currentStep: 1,
  })
}));
