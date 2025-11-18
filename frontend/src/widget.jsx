import { createRoot } from 'react-dom/client';
import ChatWidget from './widgets/ChatWidget';

// This script creates the embeddable widget
(function () {
  // Wait for DOM to be ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initWidget);
  } else {
    initWidget();
  }

  function initWidget() {
    // Get API key from script tag
    const scriptTag = document.currentScript || document.querySelector('script[data-api-key]');
    const apiKey = scriptTag?.getAttribute('data-api-key');

    if (!apiKey) {
      console.error('HelpDesk AI Widget: API key not provided');
      return;
    }

    // Create widget container
    const widgetContainer = document.createElement('div');
    widgetContainer.id = 'helpdesk-ai-widget';
    document.body.appendChild(widgetContainer);

    // Render widget
    const root = createRoot(widgetContainer);
    root.render(<ChatWidget apiKey={apiKey} />);
  }
})();
