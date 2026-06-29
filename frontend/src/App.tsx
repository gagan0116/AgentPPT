import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import AppLayout from './components/layout/AppLayout';
import UploadPage from './pages/UploadPage';
import OutlinePage from './pages/OutlinePage';
import DownloadPage from './pages/DownloadPage';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Navigate to="/generate" replace />} />
        
        <Route element={<AppLayout />}>
          <Route path="/generate" element={<UploadPage />} />
          <Route path="/generate/outline" element={<OutlinePage />} />
          <Route path="/generate/done" element={<DownloadPage />} />
          {/* History route placeholder */}
          <Route path="/history" element={<div className="p-8 text-center text-slate-500">History coming soon...</div>} />
        </Route>
        
        <Route path="*" element={<Navigate to="/generate" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
