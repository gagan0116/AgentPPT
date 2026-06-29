export type LayoutType = 
  | 'title-slide'
  | 'section-divider'
  | 'bullets'
  | 'two-column'
  | 'stats-grid'
  | 'timeline'
  | 'image-with-text'
  | 'quote'
  | 'summary';

export interface SlideOutline {
  id: string; // Client-side ID for drag and drop
  slideNumber: number;
  title: string;
  layoutType: LayoutType;
  contentNotes: string;
}

export interface UploadMetadata {
  fileName: string;
  fileType: string;
  wordCount: number;
  pageCount: number;
}

export interface OutlineMetadata {
  title: string;
  tokensUsed: number;
}
