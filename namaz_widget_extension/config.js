// Configuration - matches the Python widget's Config class
const Config = {
  // Prayer definitions
  PRAYERS: [
    { key: "Tahajjud", display: "Tahajjud", emoji: "🕋", color: "#9B59B6" },
    { key: "Fajr", display: "Fajr", emoji: "🌅", color: "#3498DB" },
    { key: "Sunrise", display: "Sunrise", emoji: "🌄", color: "#E67E22" },
    { key: "Dhuhr", display: "Dhuhr", emoji: "☀️", color: "#F1C40F" },
    { key: "Asr", display: "Asr", emoji: "🌤️", color: "#D4AC0D" },
    { key: "Maghrib", display: "Maghrib", emoji: "🌇", color: "#E74C3C" },
    { key: "Isha", display: "Isha", emoji: "🌙", color: "#27AE60" },
  ],

  // Weather icons (Open-Meteo codes)
  WEATHER_ICONS: {
    0: "☀️", 1: "🌤️", 2: "⛅", 3: "☁️",
    45: "🌫️", 48: "🌫️", 51: "🌦️", 53: "🌦️", 55: "🌧️",
    61: "🌧️", 63: "🌧️", 65: "🌧️", 66: "🌧️", 67: "🌧️",
    71: "🌨️", 73: "🌨️", 75: "❄️", 77: "❄️",
    80: "🌦️", 81: "🌧️", 82: "⛈️", 85: "🌨️", 86: "❄️",
    95: "⛈️", 96: "⛈️", 99: "⛈️",
  },

  // Cities list (same as Python widget)
  CITIES: [
    ["Bagerhat", "Bangladesh", 22.49, 89.79, "Asia/Dhaka"],
    ["Bandarban", "Bangladesh", 22.19, 92.22, "Asia/Dhaka"],
    ["Barguna", "Bangladesh", 22.00, 90.13, "Asia/Dhaka"],
    ["Barishal", "Bangladesh", 22.70, 90.37, "Asia/Dhaka"],
    ["Bhola", "Bangladesh", 22.69, 90.64, "Asia/Dhaka"],
    ["Bogura", "Bangladesh", 24.85, 89.37, "Asia/Dhaka"],
    ["Brahmanbaria", "Bangladesh", 23.96, 91.11, "Asia/Dhaka"],
    ["Chandpur", "Bangladesh", 23.23, 90.65, "Asia/Dhaka"],
    ["Chapainawabganj", "Bangladesh", 24.60, 88.27, "Asia/Dhaka"],
    ["Chattogram", "Bangladesh", 22.36, 91.80, "Asia/Dhaka"],
    ["Chuadanga", "Bangladesh", 23.64, 88.84, "Asia/Dhaka"],
    ["Cumilla", "Bangladesh", 23.46, 91.18, "Asia/Dhaka"],
    ["Cox's Bazar", "Bangladesh", 21.44, 91.97, "Asia/Dhaka"],
    ["Dhaka", "Bangladesh", 23.81, 90.41, "Asia/Dhaka"],
    ["Dinajpur", "Bangladesh", 25.63, 88.64, "Asia/Dhaka"],
    ["Faridpur", "Bangladesh", 23.61, 89.84, "Asia/Dhaka"],
    ["Feni", "Bangladesh", 23.02, 91.42, "Asia/Dhaka"],
    ["Gaibandha", "Bangladesh", 25.33, 89.55, "Asia/Dhaka"],
    ["Gazipur", "Bangladesh", 23.96, 90.43, "Asia/Dhaka"],
    ["Gopalganj", "Bangladesh", 23.00, 89.82, "Asia/Dhaka"],
    ["Habiganj", "Bangladesh", 24.38, 91.41, "Asia/Dhaka"],
    ["Jamalpur", "Bangladesh", 24.94, 89.95, "Asia/Dhaka"],
    ["Jashore", "Bangladesh", 23.17, 89.20, "Asia/Dhaka"],
    ["Jhalokati", "Bangladesh", 22.64, 90.27, "Asia/Dhaka"],
    ["Jhenaidah", "Bangladesh", 23.54, 89.16, "Asia/Dhaka"],
    ["Joypurhat", "Bangladesh", 25.10, 89.03, "Asia/Dhaka"],
    ["Khagrachhari", "Bangladesh", 23.12, 91.97, "Asia/Dhaka"],
    ["Khulna", "Bangladesh", 22.82, 89.56, "Asia/Dhaka"],
    ["Kishoreganj", "Bangladesh", 24.43, 90.78, "Asia/Dhaka"],
    ["Kurigram", "Bangladesh", 25.81, 89.64, "Asia/Dhaka"],
    ["Kushtia", "Bangladesh", 23.90, 89.12, "Asia/Dhaka"],
    ["Lakshmipur", "Bangladesh", 22.94, 90.84, "Asia/Dhaka"],
    ["Lalmonirhat", "Bangladesh", 25.91, 89.45, "Asia/Dhaka"],
    ["Madaripur", "Bangladesh", 23.18, 90.19, "Asia/Dhaka"],
    ["Magura", "Bangladesh", 23.50, 89.42, "Asia/Dhaka"],
    ["Manikganj", "Bangladesh", 23.86, 89.97, "Asia/Dhaka"],
    ["Meherpur", "Bangladesh", 23.76, 88.63, "Asia/Dhaka"],
    ["Moulvibazar", "Bangladesh", 24.49, 91.77, "Asia/Dhaka"],
    ["Munshiganj", "Bangladesh", 23.54, 90.53, "Asia/Dhaka"],
    ["Mymensingh", "Bangladesh", 24.75, 90.41, "Asia/Dhaka"],
    ["Naogaon", "Bangladesh", 24.79, 88.95, "Asia/Dhaka"],
    ["Narail", "Bangladesh", 23.17, 89.51, "Asia/Dhaka"],
    ["Narayanganj", "Bangladesh", 23.62, 90.50, "Asia/Dhaka"],
    ["Narsingdi", "Bangladesh", 23.93, 90.72, "Asia/Dhaka"],
    ["Natore", "Bangladesh", 24.42, 88.95, "Asia/Dhaka"],
    ["Netrokona", "Bangladesh", 24.88, 90.73, "Asia/Dhaka"],
    ["Nilphamari", "Bangladesh", 25.93, 88.83, "Asia/Dhaka"],
    ["Noakhali", "Bangladesh", 22.83, 91.09, "Asia/Dhaka"],
    ["Pabna", "Bangladesh", 24.01, 89.24, "Asia/Dhaka"],
    ["Panchagarh", "Bangladesh", 26.34, 88.56, "Asia/Dhaka"],
    ["Patuakhali", "Bangladesh", 22.36, 90.37, "Asia/Dhaka"],
    ["Pirojpur", "Bangladesh", 22.58, 89.98, "Asia/Dhaka"],
    ["Rajbari", "Bangladesh", 23.76, 89.65, "Asia/Dhaka"],
    ["Rajshahi", "Bangladesh", 24.37, 88.60, "Asia/Dhaka"],
    ["Rangamati", "Bangladesh", 22.66, 92.20, "Asia/Dhaka"],
    ["Rangpur", "Bangladesh", 25.75, 89.25, "Asia/Dhaka"],
    ["Satkhira", "Bangladesh", 22.72, 89.08, "Asia/Dhaka"],
    ["Shariatpur", "Bangladesh", 23.22, 90.34, "Asia/Dhaka"],
    ["Sherpur", "Bangladesh", 25.02, 90.06, "Asia/Dhaka"],
    ["Sirajganj", "Bangladesh", 24.45, 89.72, "Asia/Dhaka"],
    ["Sunamganj", "Bangladesh", 25.07, 91.40, "Asia/Dhaka"],
    ["Sylhet", "Bangladesh", 24.89, 91.87, "Asia/Dhaka"],
    ["Tangail", "Bangladesh", 24.25, 89.92, "Asia/Dhaka"],
    ["Thakurgaon", "Bangladesh", 26.03, 88.47, "Asia/Dhaka"],
    ["Dubai", "UAE", 25.20, 55.27, "Asia/Dubai"],
    ["London", "UK", 51.51, -0.13, "Europe/London"],
    ["Mecca", "Saudi Arabia", 21.43, 39.83, "Asia/Riyadh"],
    ["Medina", "Saudi Arabia", 24.47, 39.61, "Asia/Riyadh"],
    ["New York", "USA", 40.71, -74.01, "America/New_York"],
  ],

  DEFAULT_CITY: "Chattogram",
  
  // API URLs
  WEATHER_URL: "https://api.open-meteo.com/v1/forecast",
  PRAYER_URL: "https://api.aladhan.com/v1/timings",
};

// Sort cities alphabetically
Config.CITIES.sort((a, b) => a[0].localeCompare(b[0]));

// Helper to find city by name
Config.cityByName = function(name) {
  const city = this.CITIES.find(c => c[0] === name);
  return city || this.CITIES.find(c => c[0] === this.DEFAULT_CITY) || this.CITIES[0];
};
