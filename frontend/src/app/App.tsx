import { useState } from 'react';
import { WeatherDashboard } from '@/app/components/WeatherDashboard';

export default function App() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-400 via-purple-500 to-pink-500 overflow-auto">
      <WeatherDashboard />
    </div>
  );
}
