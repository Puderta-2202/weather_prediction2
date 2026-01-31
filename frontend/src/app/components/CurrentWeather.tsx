import { useEffect, useState } from "react";
import { Cloud, CloudRain, Sun, CloudSnow, CloudDrizzle } from "lucide-react";

export function CurrentWeather() {
  const [currentWeather, setCurrentWeather] = useState({
    temperature: 0,
    condition: "Memuat...",
    icon: "cloud",
    feelsLike: 0,
    description: "Sedang mengambil data cuaca",
  });

  useEffect(() => {
    const fetchWeather = async () => {
      try {
        const response = await fetch("http://127.0.0.1:8000/predict", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            tavg: 28,
            rh: 70,
            ws: 5,
          }),
        });

        const data = await response.json();

        let icon = "cloud";
        let description = "";
        let temperature = 28;

        switch (data.label) {
          case "Cerah":
            icon = "sunny";
            description = "Cuaca cerah dan panas";
            temperature = 31;
            break;

          case "Hujan Ringan":
            icon = "drizzle";
            description = "Hujan ringan di beberapa wilayah";
            temperature = 28;
            break;

          case "Hujan Sedang":
            icon = "rain";
            description = "Hujan dengan intensitas sedang";
            temperature = 26;
            break;

          case "Hujan Lebat":
            icon = "rain";
            description = "Hujan lebat disertai angin";
            temperature = 24;
            break;

          default:
            icon = "partly-cloudy";
            description = "Cuaca berawan";
            temperature = 29;
        }

        setCurrentWeather({
          temperature,
          condition: data.label,
          icon,
          feelsLike: temperature + 2,
          description,
        });
      } catch (error) {
        console.error("Gagal mengambil data cuaca:", error);
      }
    };

    fetchWeather();
  }, []);

  const getWeatherIcon = (condition: string) => {
    const iconClass = "w-32 h-32 text-white drop-shadow-lg";

    switch (condition) {
      case "sunny":
        return <Sun className={iconClass} />;
      case "rain":
        return <CloudRain className={iconClass} />;
      case "drizzle":
        return <CloudDrizzle className={iconClass} />;
      case "snow":
        return <CloudSnow className={iconClass} />;
      default:
        return <Cloud className={iconClass} />;
    }
  };

  return (
    <div className="bg-white/10 backdrop-blur-md rounded-3xl p-8 border border-white/20 shadow-2xl">
      <div className="flex flex-col md:flex-row items-center justify-between gap-6">
        <div className="flex items-center gap-6">
          {getWeatherIcon(currentWeather.icon)}
          <div>
            <div className="text-7xl md:text-8xl font-bold text-white">
              {currentWeather.temperature}°
            </div>
            <div className="text-2xl text-white/90 mt-2">
              {currentWeather.condition}
            </div>
          </div>
        </div>

        <div className="text-center md:text-right">
          <div className="text-white/80 text-lg mb-2">
            Terasa seperti {currentWeather.feelsLike}°
          </div>
          <div className="text-white/70">{currentWeather.description}</div>
          <div className="mt-4 text-white/60 text-sm">
            Terakhir diperbarui:{" "}
            {new Date().toLocaleTimeString("id-ID", {
              hour: "2-digit",
              minute: "2-digit",
            })}
          </div>
        </div>
      </div>
    </div>
  );
}
