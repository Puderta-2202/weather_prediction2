export async function predictWeather(input: {
  tavg: number;
  rh: number;
  ws: number;
}) {
  const res = await fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(input),
  });

  if (!res.ok) {
    throw new Error("Gagal memanggil API");
  }

  return res.json();
}
