import { useEffect, useState } from "react";
import { MapPin } from "lucide-react";

import { CurrentWeather } from "@/app/components/CurrentWeather";
import { HourlyForecast } from "@/app/components/HourlyForecast";
import { DailyForecast } from "@/app/components/DailyForecast";
import { AIPrediction } from "@/app/components/AIPrediction";
import { WeatherDetails } from "@/app/components/WeatherDetails";
import { WeatherAlerts } from "@/app/components/WeatherAlerts";

export function WeatherDashboard() {
  // Lokasi dikunci
  const [currentLocation] = useState("Medan, Indonesia");

  // Data hasil API
  const [prediction, setPrediction] = useState<number | null>(null);
  const [label, setLabel] = useState<string>("");

  // Ambil data dari API saat halaman dibuka
  useEffect(() => {
    const fetchPrediction = async () => {
      try {
        const response = await fetch("http://127.0.0.1:8000/predict", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            tavg: 28, // contoh data Medan
            rh: 70,
            ws: 5,
          }),
        });

        const data = await response.json();
        setPrediction(data.prediction);
        setLabel(data.label);
      } catch (error) {
        console.error("Gagal mengambil data prediksi:", error);
      }
    };

    fetchPrediction();
  }, []);

  return (
    <div className="min-h-screen p-4 md:p-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl md:text-5xl font-bold text-white mb-4 text-center drop-shadow-lg">
            Weather Prediction
          </h1>

          {/* Lokasi statis */}
          <div className="flex items-center justify-center gap-2">
            <MapPin className="w-5 h-5 text-white" />
            <span className="text-white text-lg font-medium">
              {currentLocation}
            </span>
          </div>
        </div>

        {/* Weather Alerts */}
        <WeatherAlerts />

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column */}
          <div className="lg:col-span-2 space-y-6">
            <CurrentWeather />
            <HourlyForecast />
            <DailyForecast />
          </div>

          {/* Right Column */}
          <div className="space-y-6">
            <WeatherDetails />
            <AIPrediction prediction={prediction} label={label} />
          </div>
        </div>
      </div>
    </div>
  );
}
