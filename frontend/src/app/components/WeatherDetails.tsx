import { useEffect, useState } from "react";
import {
  Wind,
  Droplets,
  Eye,
  Gauge,
  Sunrise,
  Sunset,
  CloudRain,
  Thermometer,
} from "lucide-react";

type WeatherDetail = {
  icon: any;
  label: string;
  value: string;
  color: string;
};

export function WeatherDetails() {
  const [details, setDetails] = useState<WeatherDetail[]>([]);

  useEffect(() => {
    const fetchDetails = async () => {
      try {
        const res = await fetch("http://127.0.0.1:8000/predict", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            tavg: 28,
            rh: 70,
            ws: 5,
          }),
        });

        const data = await res.json();

        const rainChance = Math.min(100, Math.round(data.prediction * 10));

        const generated: WeatherDetail[] = [
          {
            icon: Wind,
            label: "Kecepatan Angin",
            value: "5 km/h",
            color: "text-blue-200",
          },
          {
            icon: Droplets,
            label: "Kelembaban",
            value: "70%",
            color: "text-cyan-200",
          },
          {
            icon: Eye,
            label: "Jarak Pandang",
            value: rainChance > 60 ? "6 km" : "10 km",
            color: "text-purple-200",
          },
          {
            icon: Gauge,
            label: "Tekanan",
            value: "1012 mb",
            color: "text-pink-200",
          },
          {
            icon: CloudRain,
            label: "Peluang Hujan",
            value: `${rainChance}%`,
            color: "text-indigo-200",
          },
          {
            icon: Thermometer,
            label: "UV Index",
            value: rainChance > 50 ? "3 (Rendah)" : "6 (Sedang)",
            color: "text-orange-200",
          },
          {
            icon: Sunrise,
            label: "Matahari Terbit",
            value: "06:00",
            color: "text-yellow-200",
          },
          {
            icon: Sunset,
            label: "Matahari Terbenam",
            value: "18:30",
            color: "text-orange-300",
          },
        ];

        setDetails(generated);
      } catch (err) {
        console.error("Gagal mengambil detail cuaca:", err);
      }
    };

    fetchDetails();
  }, []);

  return (
    <div className="bg-white/10 backdrop-blur-md rounded-3xl p-6 border border-white/20 shadow-2xl">
      <h2 className="text-2xl font-bold text-white mb-6">Detail Cuaca</h2>
      <div className="grid grid-cols-1 gap-4">
        {details.map((detail, index) => {
          const Icon = detail.icon;
          return (
            <div
              key={index}
              className="bg-white/5 rounded-2xl p-4 flex items-center gap-4 hover:bg-white/10 transition-colors"
            >
              <div className="bg-white/10 rounded-full p-3">
                <Icon className={`w-6 h-6 ${detail.color}`} />
              </div>
              <div className="flex-1">
                <div className="text-white/70 text-sm">{detail.label}</div>
                <div className="text-white font-semibold text-lg">
                  {detail.value}
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
