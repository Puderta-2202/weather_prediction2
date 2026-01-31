import { useEffect, useState } from "react";
import { AlertTriangle, Info } from "lucide-react";

type AlertItem = {
  type: string;
  icon: any;
  title: string;
  message: string;
  color: string;
  borderColor: string;
  iconColor: string;
};

export function WeatherAlerts() {
  const [alerts, setAlerts] = useState<AlertItem[]>([]);

  useEffect(() => {
    const fetchAlert = async () => {
      try {
        const res = await fetch("http://127.0.0.1:8000/predict", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            tavg: 28,
            rh: 65,
            ws: 3,
          }),
        });

        const data = await res.json();

        let alert: AlertItem;

        switch (data.label) {
          case "Cerah":
            alert = {
              type: "info",
              icon: Info,
              title: "Tips Cuaca Hari Ini",
              message:
                "Cuaca cerah dan nyaman. Cocok untuk aktivitas luar ruangan. Gunakan sunscreen.",
              color: "from-blue-500/20 to-cyan-500/20",
              borderColor: "border-blue-300/30",
              iconColor: "text-blue-300",
            };
            break;

          case "Hujan Ringan":
            alert = {
              type: "warning",
              icon: AlertTriangle,
              title: "Waspada Hujan Ringan",
              message:
                "Terdapat potensi hujan ringan. Disarankan membawa payung.",
              color: "from-yellow-500/20 to-orange-500/20",
              borderColor: "border-yellow-300/30",
              iconColor: "text-yellow-300",
            };
            break;

          default:
            alert = {
              type: "danger",
              icon: AlertTriangle,
              title: "Peringatan Cuaca",
              message:
                "Potensi hujan sedang hingga lebat. Kurangi aktivitas di luar ruangan.",
              color: "from-red-500/20 to-pink-500/20",
              borderColor: "border-red-300/30",
              iconColor: "text-red-300",
            };
        }

        setAlerts([alert]);
      } catch (err) {
        console.error("Gagal mengambil alert cuaca:", err);
      }
    };

    fetchAlert();
  }, []);

  return (
    <div className="mb-6">
      {alerts.map((alert, index) => {
        const Icon = alert.icon;
        return (
          <div
            key={index}
            className={`bg-gradient-to-r ${alert.color} backdrop-blur-md rounded-2xl p-4 border ${alert.borderColor} shadow-lg`}
          >
            <div className="flex items-start gap-3">
              <div className="bg-white/10 rounded-full p-2 mt-0.5">
                <Icon className={`w-5 h-5 ${alert.iconColor}`} />
              </div>
              <div className="flex-1">
                <h3 className="text-white font-semibold mb-1">{alert.title}</h3>
                <p className="text-white/90 text-sm">{alert.message}</p>
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
}
