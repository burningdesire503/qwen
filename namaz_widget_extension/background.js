// Background service worker for the Namaz Widget extension
// Handles periodic data refresh and manages extension lifecycle

// Install event - can be used for initial setup
chrome.runtime.onInstalled.addListener((details) => {
  console.log('[NamazWidget] Extension installed:', details.reason);
  
  // Set default settings if this is a fresh install
  if (details.reason === 'install') {
    chrome.storage.sync.set({
      city: 'Chattogram',
      theme: 'auto'
    });
  }
});

// Optional: Handle alarms for periodic updates (if needed in future)
chrome.alarms?.onAlarm.addListener((alarm) => {
  if (alarm.name === 'refreshData') {
    console.log('[NamazWidget] Refreshing data...');
    // Data refresh happens in popup when opened
  }
});

// Keep service worker alive for debugging (optional)
// chrome.runtime.onStartup.addListener(() => {
//   console.log('[NamazWidget] Service worker started');
// });
