import { useEffect, useState } from "react";
import { Cloud, CloudRain, Sun, CloudDrizzle } from "lucide-react";

type DailyWeather = {
  day: string;
  date: string;
  high: number;
  low: number;
  rain: number;
  condition: string;
};

export function DailyForecast() {
  const [dailyData, setDailyData] = useState<DailyWeather[]>([]);
  const today = new Date();

  useEffect(() => {
    const fetchDailyForecast = async () => {
      const results: DailyWeather[] = [];

      for (let i = 0; i < 7; i++) {
        const dateObj = new Date(today.getTime() + i * 24 * 60 * 60 * 1000);

        const dayName = dateObj.toLocaleDateString("id-ID", {
          weekday: "long",
        });

        const date = dateObj.toLocaleDateString("id-ID", {
          day: "2-digit",
          month: "short",
        });

        // 🔗 INPUT KE MODEL (bisa kamu tuning)
        const tavg = 28 + i * 0.3;
        const rh = 65 - i;
        const ws = 5 + i * 0.2;

        try {
          const res = await fetch("http://127.0.0.1:8000/predict", {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify({ tavg, rh, ws }),
          });

          const data = await res.json();
          const rain = Math.round(data.prediction);

          const condition =
            rain > 60
              ? "rain"
              : rain > 40
              ? "drizzle"
              : rain > 20
              ? "partly-cloudy"
              : "sunny";

          results.push({
            day: dayName.charAt(0).toUpperCase() + dayName.slice(1),
            date,
            high: Math.round(tavg + 2),
            low: Math.round(tavg - 3),
            rain,
            condition,
          });
        } catch (error) {
          console.error("Gagal mengambil data prediksi:", error);
        }
      }

      setDailyData(results);
    };

    fetchDailyForecast();
  }, []);

  const getWeatherIcon = (condition: string) => {
    const iconClass = "w-10 h-10 text-white";

    switch (condition) {
      case "sunny":
        return <Sun className={iconClass} />;
      case "partly-cloudy":
        return <Cloud className={iconClass} />;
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
      <h2 className="text-2xl font-bold text-white mb-6">Prakiraan 7 Hari</h2>

      <div className="space-y-3">
        {dailyData.map((day, index) => (
          <div
            key={index}
            className="bg-white/10 rounded-2xl p-4 flex items-center gap-4 hover:bg-white/20 transition-colors"
          >
            {/* Hari */}
            <div className="min-w-[100px]">
              <div className="text-white font-semibold">{day.day}</div>
              <div className="text-white/60 text-sm">{day.date}</div>
            </div>

            {/* Icon */}
            <div className="flex-shrink-0">{getWeatherIcon(day.condition)}</div>

            {/* Peluang Hujan */}
            <div className="flex items-center gap-1 text-cyan-200 min-w-[60px]">
              <CloudRain className="w-4 h-4" />
              <span className="text-sm">{day.rain}%</span>
            </div>

            {/* Suhu */}
            <div className="flex-1 flex items-center gap-2 justify-end">
              <div className="flex items-center gap-2">
                <span className="text-white/60 text-sm">Min</span>
                <span className="text-white font-semibold text-lg">
                  {day.low}°
                </span>
              </div>
              <div className="w-px h-6 bg-white/30"></div>
              <div className="flex items-center gap-2">
                <span className="text-white/60 text-sm">Max</span>
                <span className="text-white font-semibold text-lg">
                  {day.high}°
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
