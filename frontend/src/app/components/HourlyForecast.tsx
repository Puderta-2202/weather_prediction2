import { useEffect, useState } from "react";
import { Cloud, CloudRain, Sun, CloudDrizzle } from "lucide-react";

type HourlyItem = {
  time: string;
  temp: number;
  condition: string;
  rain: number;
};

export function HourlyForecast() {
  const [hourlyData, setHourlyData] = useState<HourlyItem[]>([]);

  useEffect(() => {
    const fetchHourly = async () => {
      const now = new Date();
      const data: HourlyItem[] = [];

      for (let i = 0; i < 10; i++) {
        const hour = new Date(now.getTime() + i * 60 * 60 * 1000);
        const time = hour.toLocaleTimeString("id-ID", {
          hour: "2-digit",
          minute: "2-digit",
        });

        // Variasi input agar terlihat realistis
        const tavg = 28 + Math.sin(i / 2);
        const rh = 60 + i * 2;
        const ws = 3 + i * 0.3;

        try {
          const res = await fetch("http://127.0.0.1:8000/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ tavg, rh, ws }),
          });

          const result = await res.json();

          let condition = "cloudy";
          let rain = 20;

          switch (result.label) {
            case "Cerah":
              condition = "sunny";
              rain = 5;
              break;
            case "Hujan Ringan":
              condition = "drizzle";
              rain = 40;
              break;
            case "Hujan Sedang":
              condition = "rain";
              rain = 60;
              break;
            case "Hujan Lebat":
              condition = "rain";
              rain = 80;
              break;
            default:
              condition = "cloudy";
              rain = 30;
          }

          data.push({
            time,
            temp: Math.round(tavg),
            condition,
            rain,
          });
        } catch (err) {
          console.error(err);
        }
      }

      setHourlyData(data);
    };

    fetchHourly();
  }, []);

  const getWeatherIcon = (condition: string) => {
    const iconClass = "w-8 h-8 text-white";

    switch (condition) {
      case "sunny":
        return <Sun className={iconClass} />;
      case "drizzle":
        return <CloudDrizzle className={iconClass} />;
      case "rain":
        return <CloudRain className={iconClass} />;
      default:
        return <Cloud className={iconClass} />;
    }
  };

  return (
    <div className="bg-white/10 backdrop-blur-md rounded-3xl p-6 border border-white/20 shadow-2xl">
      <h2 className="text-2xl font-bold text-white mb-6">Prakiraan Per Jam</h2>

      <div className="overflow-x-auto pb-2">
        <div className="flex gap-4 min-w-max">
          {hourlyData.map((hour, index) => (
            <div
              key={index}
              className="bg-white/10 rounded-2xl p-4 min-w-[100px] hover:bg-white/20 transition-all hover:scale-105"
            >
              <div className="text-white/80 text-sm text-center mb-3">
                {hour.time}
              </div>
              <div className="flex justify-center mb-3">
                {getWeatherIcon(hour.condition)}
              </div>
              <div className="text-white font-bold text-xl text-center mb-2">
                {hour.temp}°
              </div>
              <div className="flex items-center justify-center gap-1 text-cyan-200 text-xs">
                <CloudRain className="w-3 h-3" />
                <span>{hour.rain}%</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
