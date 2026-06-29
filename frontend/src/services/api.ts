import axios from 'axios';
import type { SlideOutline, UploadMetadata, OutlineMetadata } from '../types';

const API_BASE = 'http://localhost:8000/api';

export const api = {
  async uploadDocument(file: File) {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await axios.post(`${API_BASE}/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    
    return response.data as { documentId: string; metadata: UploadMetadata };
  },

  async generateOutline(documentId: string, presetType: string, customInstructions?: string) {
    const response = await axios.post(`${API_BASE}/outline`, {
      documentId,
      presetType,
      customInstructions,
    });
    
    return response.data as { outline: Omit<SlideOutline, 'id'>[]; metadata: OutlineMetadata };
  },

  async generatePresentation(documentId: string, outline: SlideOutline[]) {
    // Strip client-only 'id' field before sending to backend
    const cleanOutline = outline.map(({ id, ...rest }) => rest);
    
    const response = await axios.post(`${API_BASE}/generate`, {
      documentId,
      outline: cleanOutline,
    });
    
    return response.data as { generationId: string; status: string };
  },
  
  getDownloadUrl(generationId: string) {
    return `${API_BASE}/download/${generationId}`;
  }
};
