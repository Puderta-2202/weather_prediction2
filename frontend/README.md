# Panduan Setup & Menjalankan Weather Prediction (React)

Panduan lengkap untuk setup dan menjalankan aplikasi Weather Prediction menggunakan React + Vite.

## Persiapan

### System Requirements
- Node.js version 18.x atau lebih tinggi
- npm atau pnpm atau yarn
- Code editor (VS Code, WebStorm, dll)

---

## Langkah 1: Clone/Download Project

```bash
# Jika menggunakan Git
git clone <repository-url>
cd weather-prediction

# Atau ekstrak file ZIP ke folder weather-prediction
```

---

## Langkah 2: Install Dependencies

```bash
# Menggunakan npm (default)
npm install

# Atau menggunakan pnpm (lebih cepat)
pnpm install

# Atau menggunakan yarn
yarn install
```

---

## Langkah 3: Jalankan Development Server

```bash
# Menggunakan npm
npm run dev

# Atau menggunakan pnpm
pnpm dev

# Atau menggunakan yarn
yarn dev
```

Aplikasi akan berjalan di `http://localhost:5173` (atau port lain jika 5173 sudah digunakan)

---

## Langkah 4: Build untuk Production

```bash
# Build aplikasi
npm run build

# Hasil build akan ada di folder 'dist'
```

---

## Langkah 5: Preview Production Build (Optional)

```bash
# Preview hasil build
npm run preview
```

---

## Struktur Folder Project

```
weather-prediction/
├── src/
│   ├── app/
│   │   ├── components/
│   │   │   ├── WeatherDashboard.tsx    # Komponen utama dashboard
│   │   │   ├── CurrentWeather.tsx      # Tampilan cuaca saat ini
│   │   │   ├── HourlyForecast.tsx      # Prakiraan per jam
│   │   │   ├── DailyForecast.tsx       # Prakiraan 7 hari
│   │   │   ├── WeatherDetails.tsx      # Detail cuaca lengkap
│   │   │   ├── AIPrediction.tsx        # Prediksi AI dengan chart
│   │   │   └── WeatherAlerts.tsx       # Tips dan alert cuaca
│   │   └── App.tsx                     # Entry point aplikasi
│   ├── styles/
│   │   ├── theme.css                   # Theme dan variabel CSS
│   │   └── fonts.css                   # Font imports
│   ├── index.html                      # HTML template
│   └── main.tsx                        # Main entry
├── package.json                        # Dependencies
├── vite.config.ts                      # Vite configuration
└── tsconfig.json                       # TypeScript configuration
```

---

## Integrasi dengan Weather API (Optional)

Jika ingin menggunakan data cuaca real dari API, berikut caranya:

### Option 1: OpenWeatherMap API (Gratis)

#### 1. Daftar API Key
- Kunjungi [OpenWeatherMap](https://openweathermap.org/api)
- Buat akun gratis
- Dapatkan API key dari dashboard

#### 2. Buat File Environment
Buat file `.env` di root project:

```env
VITE_OPENWEATHER_API_KEY=your_api_key_here
```

#### 3. Install Axios (Optional)
```bash
npm install axios
```

#### 4. Buat Service untuk Fetch Data
Buat file `src/services/weatherService.ts`:

```typescript
import axios from 'axios';

const API_KEY = import.meta.env.VITE_OPENWEATHER_API_KEY;
const BASE_URL = 'https://api.openweathermap.org/data/2.5';

export const weatherService = {
  async getCurrentWeather(city: string) {
    try {
      const response = await axios.get(`${BASE_URL}/weather`, {
        params: {
          q: city,
          appid: API_KEY,
          units: 'metric',
          lang: 'id'
        }
      });
      return response.data;
    } catch (error) {
      console.error('Error fetching current weather:', error);
      throw error;
    }
  },

  async getForecast(city: string) {
    try {
      const response = await axios.get(`${BASE_URL}/forecast`, {
        params: {
          q: city,
          appid: API_KEY,
          units: 'metric',
          lang: 'id'
        }
      });
      return response.data;
    } catch (error) {
      console.error('Error fetching forecast:', error);
      throw error;
    }
  },

  async getAIPrediction(city: string) {
    // Untuk prediksi AI, Anda bisa menggunakan API khusus
    // Atau implementasi AI model sendiri
    try {
      const response = await axios.get(`${BASE_URL}/forecast/daily`, {
        params: {
          q: city,
          appid: API_KEY,
          units: 'metric',
          lang: 'id',
          cnt: 14 // 14 days forecast
        }
      });
      return response.data;
    } catch (error) {
      console.error('Error fetching AI prediction:', error);
      throw error;
    }
  }
};
```

#### 5. Update Component untuk Menggunakan API
Contoh update `WeatherDashboard.tsx`:

```tsx
import { useState, useEffect } from 'react';
import { weatherService } from '@/services/weatherService';

export function WeatherDashboard() {
  const [currentLocation, setCurrentLocation] = useState('Jakarta');
  const [weatherData, setWeatherData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchWeatherData(currentLocation);
  }, [currentLocation]);

  const fetchWeatherData = async (city: string) => {
    setLoading(true);
    try {
      const [current, forecast] = await Promise.all([
        weatherService.getCurrentWeather(city),
        weatherService.getForecast(city)
      ]);
      
      setWeatherData({ current, forecast });
    } catch (error) {
      console.error('Failed to fetch weather data:', error);
    } finally {
      setLoading(false);
    }
  };

  // ... rest of component
}
```

### Option 2: WeatherAPI.com (Alternatif)

```typescript
const API_KEY = import.meta.env.VITE_WEATHER_API_KEY;
const BASE_URL = 'https://api.weatherapi.com/v1';

export const weatherService = {
  async getCurrentWeather(city: string) {
    const response = await axios.get(`${BASE_URL}/current.json`, {
      params: {
        key: API_KEY,
        q: city,
        lang: 'id'
      }
    });
    return response.data;
  },

  async getForecast(city: string, days: number = 7) {
    const response = await axios.get(`${BASE_URL}/forecast.json`, {
      params: {
        key: API_KEY,
        q: city,
        days: days,
        lang: 'id'
      }
    });
    return response.data;
  }
};
```

---

## Deploy ke Production

### Option 1: Vercel (Recommended - Gratis)

```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy
vercel

# Deploy ke production
vercel --prod
```

### Option 2: Netlify

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Login
netlify login

# Build dan deploy
npm run build
netlify deploy --prod --dir=dist
```

### Option 3: GitHub Pages

1. Install gh-pages:
```bash
npm install --save-dev gh-pages
```

2. Tambahkan scripts di `package.json`:
```json
{
  "scripts": {
    "predeploy": "npm run build",
    "deploy": "gh-pages -d dist"
  },
  "homepage": "https://username.github.io/weather-prediction"
}
```

3. Deploy:
```bash
npm run deploy
```

### Option 4: Hostinger/cPanel/Shared Hosting

1. Build aplikasi:
```bash
npm run build
```

2. Upload semua file dari folder `dist` ke public_html atau folder web server

3. Pastikan file `.htaccess` untuk routing (jika menggunakan Apache):
```apache
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteBase /
  RewriteRule ^index\.html$ - [L]
  RewriteCond %{REQUEST_FILENAME} !-f
  RewriteCond %{REQUEST_FILENAME} !-d
  RewriteRule . /index.html [L]
</IfModule>
```

---

## Kustomisasi

### Mengubah Warna Gradient

Edit `src/app/App.tsx`:

```tsx
// Gradient saat ini
<div className="min-h-screen bg-gradient-to-br from-blue-400 via-purple-500 to-pink-500">

// Contoh gradient lain:
// Sunset theme
<div className="min-h-screen bg-gradient-to-br from-orange-400 via-red-500 to-purple-600">

// Ocean theme
<div className="min-h-screen bg-gradient-to-br from-cyan-400 via-blue-500 to-indigo-600">

// Night theme
<div className="min-h-screen bg-gradient-to-br from-gray-800 via-purple-900 to-violet-900">
```

### Mengubah Font

Edit `src/styles/fonts.css`:

```css
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

/* Lalu update di theme.css */
@theme {
  --font-family: 'Poppins', system-ui, -apple-system, sans-serif;
}
```

---

## Troubleshooting

### Port sudah digunakan
```bash
# Gunakan port lain
npm run dev -- --port 3000
```

### Module not found
```bash
# Hapus node_modules dan install ulang
rm -rf node_modules
npm install
```

### Build error
```bash
# Clear cache dan build ulang
rm -rf node_modules dist
npm install
npm run build
```

### Environment variables tidak terbaca
- Pastikan file `.env` ada di root project
- Pastikan nama variable dimulai dengan `VITE_`
- Restart development server setelah menambah env variable

---

## Performance Optimization

### 1. Lazy Loading Components
```tsx
import { lazy, Suspense } from 'react';

const AIPrediction = lazy(() => import('@/app/components/AIPrediction'));

function App() {
  return (
    <Suspense fallback={<div>Loading...</div>}>
      <AIPrediction />
    </Suspense>
  );
}
```

### 2. Memoization
```tsx
import { memo } from 'react';

export const CurrentWeather = memo(function CurrentWeather() {
  // component code
});
```

### 3. Image Optimization
```bash
# Install vite-plugin-image-optimizer
npm install --save-dev vite-plugin-image-optimizer
```

---

## Tips Development

1. **Hot Module Replacement (HMR)**: Perubahan akan langsung terlihat tanpa refresh halaman
2. **TypeScript**: Gunakan type checking untuk menghindari error
3. **ESLint**: Install ESLint untuk code quality
4. **Prettier**: Format code secara konsisten
5. **Git**: Gunakan version control untuk tracking perubahan

---

## Resources

- [Vite Documentation](https://vitejs.dev)
- [React Documentation](https://react.dev)
- [Tailwind CSS v4](https://tailwindcss.com)
- [Recharts Documentation](https://recharts.org)
- [Lucide Icons](https://lucide.dev)
- [OpenWeatherMap API](https://openweathermap.org/api)
- [WeatherAPI](https://www.weatherapi.com)

---

## FAQ

**Q: Apakah aplikasi ini gratis?**
A: Ya, semua library yang digunakan adalah open source dan gratis.

**Q: Bisakah digunakan untuk project komersial?**
A: Ya, semua dependencies menggunakan license yang memperbolehkan penggunaan komersial.

**Q: Bagaimana cara menambahkan dark mode?**
A: Anda bisa menggunakan library seperti `next-themes` atau implementasi sendiri dengan Context API.

**Q: Apakah data cuaca real-time?**
A: Saat ini menggunakan mock data. Untuk data real, ikuti panduan integrasi API di atas.

**Q: Berapa biaya API OpenWeatherMap?**
A: Tier gratis memberikan 1000 API calls per hari, sudah cukup untuk development dan small apps.

---

## Support & Contribution

Jika menemukan bug atau ingin request fitur:
1. Buat issue di repository
2. Fork dan submit pull request
3. Dokumentasikan perubahan dengan jelas

Happy Coding! 🚀☀️🌧️
