import { Outlet } from 'react-router-dom';
import Header from './Header';
import Sidebar from './Sidebar';

export default function AppLayout() {
  return (
    <div className="flex h-screen bg-white">
      {/* Sidebar */}
      <Sidebar />
      
      {/* Main Content Area */}
      <div className="flex-1 flex flex-col min-w-0 overflow-hidden relative">
        {/* Background Gradient matching index.css (fallback if not in css) */}
        <div className="absolute inset-0 bg-gradient-to-br from-[#fdfbf6] to-[#f4f5f7] z-0" />
        
        <Header />
        
        <main className="flex-1 overflow-y-auto z-10 relative">
          <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8 h-full">
            <Outlet />
          </div>
        </main>
      </div>
    </div>
  );
}
