import { Button } from '@/components/livekit/button';

// Health-focused icon with heart + chat bubble
function WellnessIcon() {
  return (
    <svg
      width="80"
      height="80"
      viewBox="0 0 80 80"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      className="mb-6"
    >
      {/* Gradient definition */}
      <defs>
        <linearGradient id="wellness-gradient" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" style={{ stopColor: '#10b981', stopOpacity: 1 }} />
          <stop offset="100%" style={{ stopColor: '#059669', stopOpacity: 1 }} />
        </linearGradient>
      </defs>
      
      {/* Circular background */}
      <circle cx="40" cy="40" r="38" fill="url(#wellness-gradient)" opacity="0.1" />
      
      {/* Heart shape */}
      <path
        d="M40 55L36 51.5C28 44.5 23 40 23 34C23 29.5 26.5 26 31 26C33.5 26 36 27 38 29C38.5 29.5 39 30 40 30.5C41 30 41.5 29.5 42 29C44 27 46.5 26 49 26C53.5 26 57 29.5 57 34C57 40 52 44.5 44 51.5L40 55Z"
        fill="url(#wellness-gradient)"
      />
      
      {/* Chat bubble with sparkle */}
      <circle cx="58" cy="24" r="12" fill="#10b981" />
      <path
        d="M58 18C60.2091 18 62 19.7909 62 22C62 24.2091 60.2091 26 58 26C55.7909 26 54 24.2091 54 22C54 19.7909 55.7909 18 58 18Z"
        fill="white"
      />
      <path
        d="M56 28L58 30L60 28"
        stroke="white"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
}

interface WelcomeViewProps {
  startButtonText: string;
  onStartCall: () => void;
}

export const WelcomeView = ({
  startButtonText,
  onStartCall,
  ref,
}: React.ComponentProps<'div'> & WelcomeViewProps) => {
  return (
    <div ref={ref} className="relative min-h-screen">
      {/* Main content */}
      <section className="flex flex-col items-center justify-center text-center px-6 py-16 min-h-[80vh]">
        <WellnessIcon />
        
        {/* Headline */}
        <h1 className="text-4xl md:text-5xl font-bold text-foreground mb-4 max-w-2xl">
          Your Daily Wellness
          <span className="block text-transparent bg-clip-text bg-gradient-to-r from-green-500 to-emerald-600">
            Companion
          </span>
        </h1>
        
        {/* Subheadline */}
        <p className="text-muted-foreground text-lg md:text-xl max-w-xl leading-relaxed mb-8">
          Chat live with your AI health companion. Check in daily, set goals, and build better habits - all through natural conversation.
        </p>

        {/* Feature pills */}
        <div className="flex flex-wrap gap-3 justify-center mb-10 max-w-lg">
          <span className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-green-50 dark:bg-green-950/30 text-green-700 dark:text-green-400 text-sm font-medium">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
              <path d="M13.3333 4L6 11.3333L2.66666 8" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            </svg>
            Daily Check-ins
          </span>
          <span className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-green-50 dark:bg-green-950/30 text-green-700 dark:text-green-400 text-sm font-medium">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
              <path d="M13.3333 4L6 11.3333L2.66666 8" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            </svg>
            Mood Tracking
          </span>
          <span className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-green-50 dark:bg-green-950/30 text-green-700 dark:text-green-400 text-sm font-medium">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
              <path d="M13.3333 4L6 11.3333L2.66666 8" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            </svg>
            Goal Setting
          </span>
        </div>
        
        {/* CTA Button */}
        <Button 
          variant="primary" 
          size="lg" 
          onClick={onStartCall} 
          className="w-full max-w-sm h-14 text-lg font-semibold rounded-full bg-gradient-to-r from-green-500 to-emerald-600 hover:from-green-600 hover:to-emerald-700 shadow-lg hover:shadow-xl transition-all duration-200"
        >
          {startButtonText}
        </Button>
        
        {/* Privacy note */}
        <p className="text-xs text-muted-foreground mt-4 flex items-center gap-1">
          <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
            <path d="M6 0L7.5 3H11L8 5.5L9 9L6 7L3 9L4 5.5L1 3H4.5L6 0Z" fill="currentColor"/>
          </svg>
          Your conversations are private and secure
        </p>
      </section>

      {/* Footer */}
      <div className="fixed bottom-0 left-0 right-0 bg-background/80 backdrop-blur-sm border-t border-border">
        <div className="container mx-auto px-6 py-4">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <p className="text-muted-foreground text-xs md:text-sm text-center md:text-left">
              <span className="font-medium text-foreground">Note:</span> This is a supportive companion, not a medical professional. For medical concerns, please consult a healthcare provider.
            </p>
            <a
              target="_blank"
              rel="noopener noreferrer"
              href="https://docs.livekit.io/agents/start/voice-ai/"
              className="text-xs md:text-sm text-green-600 dark:text-green-400 hover:text-green-700 dark:hover:text-green-300 font-medium underline underline-offset-2"
            >
              Need help? View docs →
            </a>
          </div>
        </div>
      </div>
    </div>
  );
};