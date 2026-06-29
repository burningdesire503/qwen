// Main popup script
class NamazWidgetPopup {
  constructor() {
    // State
    this.prayerTimes = {};
    this.hijriInfo = {};
    this.weatherInfo = {};
    this.activePrayer = '';
    this.settings = {
      city: Config.DEFAULT_CITY,
      theme: 'auto'
    };
    
    // DOM Elements
    this.elements = {
      date: document.getElementById('date'),
      hijriDate: document.getElementById('hijri-date'),
      clock: document.getElementById('clock'),
      cityName: document.getElementById('city-name'),
      weatherIcon: document.getElementById('weather-icon'),
      weatherTemp: document.getElementById('weather-temp'),
      weatherFeels: document.getElementById('weather-feels'),
      weatherDetail: document.getElementById('weather-detail'),
      prayerList: document.getElementById('prayer-list'),
      settingsBtn: document.getElementById('settings-btn'),
      modalOverlay: document.getElementById('modal-overlay'),
      modalClose: document.getElementById('modal-close'),
      citySearch: document.getElementById('city-search'),
      cityList: document.getElementById('city-list'),
      themeButtons: document.querySelectorAll('.theme-btn')
    };
    
    this.init();
  }
  
  async init() {
    // Load saved settings
    await this.loadSettings();
    
    // Apply theme
    this.applyTheme();
    
    // Setup event listeners
    this.setupEventListeners();
    
    // Build prayer list UI
    this.buildPrayerList();
    
    // Populate city list
    this.populateCityList();
    
    // Fetch initial data
    await this.fetchData();
    
    // Start update loop
    this.startUpdateLoop();
  }
  
  async loadSettings() {
    return new Promise((resolve) => {
      chrome.storage.sync.get(['city', 'theme'], (result) => {
        if (result.city) this.settings.city = result.city;
        if (result.theme) this.settings.theme = result.theme;
        resolve();
      });
    });
  }
  
  saveSettings() {
    chrome.storage.sync.set({
      city: this.settings.city,
      theme: this.settings.theme
    });
  }
  
  applyTheme() {
    let theme = this.settings.theme;
    if (theme === 'auto') {
      const isDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      theme = isDark ? 'dark' : 'light';
    }
    document.documentElement.setAttribute('data-theme', theme);
  }
  
  setupEventListeners() {
    // Settings button
    this.elements.settingsBtn.addEventListener('click', () => {
      this.elements.modalOverlay.classList.add('show');
    });
    
    // Modal close
    this.elements.modalClose.addEventListener('click', () => {
      this.elements.modalOverlay.classList.remove('show');
    });
    
    // Close modal on overlay click
    this.elements.modalOverlay.addEventListener('click', (e) => {
      if (e.target === this.elements.modalOverlay) {
        this.elements.modalOverlay.classList.remove('show');
      }
    });
    
    // Theme buttons
    this.elements.themeButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        this.elements.themeButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        this.settings.theme = btn.dataset.theme;
        this.saveSettings();
        this.applyTheme();
      });
    });
    
    // City search
    this.elements.citySearch.addEventListener('input', (e) => {
      this.filterCities(e.target.value);
    });
    
    // Set active theme button
    const activeThemeBtn = document.querySelector(`.theme-btn[data-theme="${this.settings.theme}"]`);
    if (activeThemeBtn) {
      this.elements.themeButtons.forEach(b => b.classList.remove('active'));
      activeThemeBtn.classList.add('active');
    }
  }
  
  buildPrayerList() {
    this.elements.prayerList.innerHTML = '';
    Config.PRAYERS.forEach(prayer => {
      const row = document.createElement('div');
      row.className = 'prayer-row';
      row.id = `prayer-${prayer.key}`;
      row.innerHTML = `
        <div class="prayer-left">
          <span class="prayer-icon" style="color: ${prayer.color}">${prayer.emoji}</span>
          <span class="prayer-name">${prayer.display}</span>
        </div>
        <span class="prayer-time" id="time-${prayer.key}">--:--</span>
      `;
      this.elements.prayerList.appendChild(row);
    });
  }
  
  populateCityList(filter = '') {
    this.elements.cityList.innerHTML = '';
    const filtered = filter 
      ? Config.CITIES.filter(c => c[0].toLowerCase().includes(filter.toLowerCase()))
      : Config.CITIES;
    
    filtered.forEach(city => {
      const item = document.createElement('div');
      item.className = 'city-item';
      if (city[0] === this.settings.city) {
        item.classList.add('selected');
      }
      item.textContent = city[0];
      item.addEventListener('click', () => this.selectCity(city[0]));
      this.elements.cityList.appendChild(item);
    });
  }
  
  filterCities(searchText) {
    this.populateCityList(searchText);
  }
  
  async selectCity(cityName) {
    this.settings.city = cityName;
    this.saveSettings();
    this.populateCityList();
    this.elements.cityName.textContent = cityName;
    await this.fetchData();
  }
  
  async fetchData() {
    const city = Config.cityByName(this.settings.city);
    const [name, country, lat, lon, timezone] = city;
    
    // Update city name display
    this.elements.cityName.textContent = name;
    
    // Fetch prayer times and weather in parallel
    const [prayerResult, weatherResult] = await Promise.all([
      DataAPI.fetchPrayerTimes(lat, lon),
      DataAPI.fetchWeather(lat, lon, timezone)
    ]);
    
    if (prayerResult) {
      this.prayerTimes = prayerResult.timings;
      this.hijriInfo = prayerResult.hijri;
      this.refreshPrayerUI();
    }
    
    if (weatherResult) {
      this.weatherInfo = weatherResult;
      this.refreshWeatherUI();
    }
  }
  
  refreshPrayerUI() {
    // Compute Tahajjud time
    const fajrRaw = this.prayerTimes.Fajr?.split(' ')[0] || '';
    const ishaRaw = this.prayerTimes.Isha?.split(' ')[0] || '';
    if (fajrRaw && ishaRaw) {
      const tahajjud = DataAPI.computeTahajjud(fajrRaw, ishaRaw);
      if (tahajjud) {
        this.prayerTimes.Tahajjud = tahajjud;
      }
    }
    
    // Update prayer times in UI
    Config.PRAYERS.forEach(prayer => {
      const timeEl = document.getElementById(`time-${prayer.key}`);
      if (timeEl) {
        let timeValue = this.prayerTimes[prayer.key];
        if (!timeValue && prayer.key === 'Tahajjud') {
          timeValue = this.prayerTimes.Tahajjud;
        }
        if (timeValue) {
          const time24h = timeValue.split(' ')[0];
          timeEl.textContent = DataAPI.to12Hour(time24h);
        } else {
          timeEl.textContent = '--:--';
        }
      }
    });
    
    // Update active prayer
    this.updateActivePrayer();
  }
  
  updateActivePrayer() {
    const now = new Date();
    const nowMins = now.getHours() * 60 + now.getMinutes();
    
    const orderedKeys = ['Tahajjud', 'Fajr', 'Sunrise', 'Dhuhr', 'Asr', 'Maghrib', 'Isha'];
    const prayerMins = [];
    
    orderedKeys.forEach(key => {
      const timeStr = this.prayerTimes[key]?.split(' ')[0];
      if (timeStr) {
        const [h, m] = timeStr.split(':').map(Number);
        prayerMins.push({ mins: h * 60 + m, key });
      }
    });
    
    prayerMins.sort((a, b) => a.mins - b.mins);
    
    let active = '';
    const fajrMins = prayerMins.find(p => p.key === 'Fajr')?.mins;
    
    if (fajrMins !== undefined && nowMins < fajrMins) {
      active = this.prayerTimes.Tahajjud ? 'Tahajjud' : 'Isha';
    } else {
      for (const { mins, key } of prayerMins) {
        if (nowMins >= mins) {
          active = key;
        } else {
          break;
        }
      }
    }
    
    this.activePrayer = active;
    
    // Update UI to highlight active prayer
    Config.PRAYERS.forEach(prayer => {
      const row = document.getElementById(`prayer-${prayer.key}`);
      if (row) {
        if (prayer.key === active) {
          row.classList.add('active');
        } else {
          row.classList.remove('active');
        }
      }
    });
  }
  
  refreshWeatherUI() {
    const w = this.weatherInfo;
    if (!w) return;
    
    const icon = DataAPI.getWeatherIcon(w.code);
    this.elements.weatherIcon.textContent = icon;
    this.elements.weatherTemp.textContent = `${w.temp}°C`;
    this.elements.weatherFeels.textContent = `Feels ${w.feelsLike}°C`;
    this.elements.weatherDetail.textContent = `💧 ${w.humidity}%`;
  }
  
  refreshClock() {
    const city = Config.cityByName(this.settings.city);
    const timezone = city[4];
    
    try {
      const now = new Date();
      const options = { timeZone: timezone };
      
      // Format date
      const dateStr = now.toLocaleDateString('en-US', {
        ...options,
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      });
      this.elements.date.textContent = dateStr;
      
      // Format clock
      const timeStr = now.toLocaleTimeString('en-US', {
        ...options,
        hour: '2-digit',
        minute: '2-digit',
        hour12: true
      });
      this.elements.clock.textContent = timeStr;
      
      // Format Hijri date
      if (this.hijriInfo.day && this.hijriInfo.month && this.hijriInfo.year) {
        this.elements.hijriDate.textContent = 
          `${this.hijriInfo.day} ${this.hijriInfo.month} ${this.hijriInfo.year} AH`;
      }
    } catch (error) {
      console.error('[NamazWidget] Clock error:', error);
    }
  }
  
  startUpdateLoop() {
    // Update clock every second
    setInterval(() => {
      this.refreshClock();
      this.updateActivePrayer();
    }, 1000);
    
    // Refresh data every 10 minutes
    setInterval(() => {
      this.fetchData();
    }, 10 * 60 * 1000);
    
    // Initial clock update
    this.refreshClock();
  }
}

// Initialize the widget when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
  new NamazWidgetPopup();
});
