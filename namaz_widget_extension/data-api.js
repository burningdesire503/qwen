// Data API - handles fetching prayer times and weather data
const DataAPI = {
  // Fetch weather data from Open-Meteo
  async fetchWeather(lat, lon, timezone) {
    try {
      const params = new URLSearchParams({
        latitude: lat,
        longitude: lon,
        timezone: timezone,
        current: 'temperature_2m,relative_humidity_2m,apparent_temperature,weather_code'
      });
      
      const response = await fetch(`${Config.WEATHER_URL}?${params}`);
      if (!response.ok) throw new Error('Weather fetch failed');
      
      const data = await response.json();
      const current = data.current || {};
      
      return {
        temp: Math.round(current.temperature_2m || 0),
        feelsLike: Math.round(current.apparent_temperature || 0),
        humidity: current.relative_humidity_2m || 0,
        code: current.weather_code || 0
      };
    } catch (error) {
      console.error('[DataAPI] Weather error:', error);
      return null;
    }
  },

  // Fetch prayer times from Aladhan API
  async fetchPrayerTimes(lat, lon, method = 1) {
    try {
      const today = new Date();
      const dateStr = today.toLocaleDateString('en-GB').replace(/\//g, '-');
      
      const params = new URLSearchParams({
        latitude: lat,
        longitude: lon,
        method: method,
        date: dateStr.split('-').reverse().join('-') // DD-MM-YYYY format
      });
      
      const response = await fetch(`${Config.PRAYER_URL}?${params}`);
      if (!response.ok) throw new Error('Prayer times fetch failed');
      
      const data = await response.json();
      const timings = data.data?.timings || {};
      const hijri = data.data?.date?.hijri || {};
      
      return {
        timings: timings,
        hijri: {
          day: hijri.day || '',
          month: hijri.month?.en || '',
          year: hijri.year || ''
        }
      };
    } catch (error) {
      console.error('[DataAPI] Prayer error:', error);
      return null;
    }
  },

  // Get weather icon based on weather code
  getWeatherIcon(code) {
    return Config.WEATHER_ICONS[code] || '🌡️';
  },

  // Convert 24h time to 12h format
  to12Hour(time24h) {
    try {
      // Handle times with seconds (e.g., "05:30:00")
      const parts = time24h.split(':')[0];
      const [h, m] = time24h.split(':').map(Number);
      const period = h < 12 ? 'AM' : 'PM';
      const h12 = h % 12 || 12;
      return `${h12}:${m.toString().padStart(2, '0')} ${period}`;
    } catch (error) {
      return time24h;
    }
  },

  // Compute Tahajjud time (last third of night)
  computeTahajjud(fajrTime, ishaTime) {
    try {
      const [ih, im] = ishaTime.split(':').map(Number);
      const [fh, fm] = fajrTime.split(':').map(Number);
      
      let ishaMins = ih * 60 + im;
      let fajrMins = fh * 60 + fm;
      
      if (fajrMins <= ishaMins) {
        fajrMins += 24 * 60;
      }
      
      const nightLength = fajrMins - ishaMins;
      const tahajjudMins = (ishaMins + (2 * nightLength) / 3) % (24 * 60);
      
      const hours = Math.floor(tahajjudMins / 60);
      const mins = Math.floor(tahajjudMins % 60);
      return `${hours}:${mins.toString().padStart(2, '0')}`;
    } catch (error) {
      return null;
    }
  }
};
