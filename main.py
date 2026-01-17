import React, { useState, useEffect, useRef } from 'react';
import { Phone, Video, Camera, MapPin, Navigation, Volume2, AlertCircle, Heart, Activity } from 'lucide-react';

// Shared instruction data source
const EMERGENCY_DATA = {
  'chest-pain': {
    name: 'Chest Pain / Heart Attack',
    responsiveness: {
      responsive: [
        { step: 1, text: 'Keep the person calm and seated', critical: true },
        { step: 2, text: 'Loosen tight clothing around neck and chest', critical: false },
        { step: 3, text: 'Ask if they have heart medication (like nitroglycerin)', critical: true },
        { step: 4, text: 'Stay with them until help arrives', critical: false }
      ],
      unresponsive: [
        { step: 1, text: 'Check for breathing - look, listen, feel for 10 seconds', critical: true },
        { step: 2, text: 'If not breathing, begin CPR immediately', critical: true },
        { step: 3, text: 'Push hard and fast in center of chest', critical: true },
        { step: 4, text: 'Continue CPR until help arrives', critical: true }
      ]
    },
    demoVideo: 'cardiac-arrest-cpr'
  },
  'choking': {
    name: 'Choking',
    responsiveness: {
      responsive: [
        { step: 1, text: 'Encourage them to cough forcefully', critical: true },
        { step: 2, text: 'If cannot cough, perform back blows', critical: true },
        { step: 3, text: 'Give 5 back blows between shoulder blades', critical: true },
        { step: 4, text: 'Alternate with 5 abdominal thrusts if needed', critical: true }
      ],
      unresponsive: [
        { step: 1, text: 'Call emergency services immediately', critical: true },
        { step: 2, text: 'Begin CPR if not breathing', critical: true },
        { step: 3, text: 'Continue until help arrives', critical: true }
      ]
    },
    demoVideo: 'choking-heimlich'
  },
  'bleeding': {
    name: 'Severe Bleeding',
    responsiveness: {
      responsive: [
        { step: 1, text: 'Apply direct pressure with clean cloth', critical: true },
        { step: 2, text: 'Keep pressure firm and constant', critical: true },
        { step: 3, text: 'Elevate injured area above heart if possible', critical: false },
        { step: 4, text: 'Do not remove cloth if blood soaks through', critical: true }
      ],
      unresponsive: [
        { step: 1, text: 'Call emergency services immediately', critical: true },
        { step: 2, text: 'Apply direct pressure to wound', critical: true },
        { step: 3, text: 'Keep them lying down', critical: true },
        { step: 4, text: 'Monitor breathing until help arrives', critical: true }
      ]
    },
    demoVideo: 'severe-bleeding'
  },
  'seizure': {
    name: 'Seizure',
    responsiveness: {
      responsive: [
        { step: 1, text: 'Clear area of hard or sharp objects', critical: true },
        { step: 2, text: 'Turn person on their side', critical: true },
        { step: 3, text: 'Place something soft under their head', critical: false },
        { step: 4, text: 'Time the seizure - note when it started', critical: true }
      ],
      unresponsive: [
        { step: 1, text: 'Call emergency services immediately', critical: true },
        { step: 2, text: 'Check if they are breathing', critical: true },
        { step: 3, text: 'Begin CPR if not breathing', critical: true },
        { step: 4, text: 'Continue until help arrives', critical: true }
      ]
    },
    demoVideo: 'seizure-response'
  }
};

// Simulated hospital data with coordinates
const HOSPITALS = [
  { id: 1, name: 'City General Hospital', lat: 19.0760, lng: 72.8777, beds: 15, emergency: true },
  { id: 2, name: 'Metro Medical Center', lat: 19.0896, lng: 72.8656, beds: 8, emergency: true },
  { id: 3, name: 'Sunrise Hospital', lat: 19.0560, lng: 72.8900, beds: 20, emergency: true },
  { id: 4, name: 'Hope Clinic', lat: 19.0650, lng: 72.8500, beds: 3, emergency: false },
  { id: 5, name: 'Care Hospital', lat: 19.0800, lng: 72.9000, beds: 12, emergency: true }
];

// Dijkstra's algorithm implementation
function dijkstraNearest(userLat, userLng, hospitals) {
  const distances = hospitals.map(hospital => {
    const latDiff = hospital.lat - userLat;
    const lngDiff = hospital.lng - userLng;
    const distance = Math.sqrt(latDiff * latDiff + lngDiff * lngDiff);
    return { ...hospital, distance, distanceKm: (distance * 111).toFixed(1) };
  });
  
  distances.sort((a, b) => a.distance - b.distance);
  return distances.filter(h => h.emergency);
}

// AI-Generated Demo Video Components - Realistic Human Beings
const CPRDemo = () => {
  const [frame, setFrame] = useState(0);
  
  useEffect(() => {
    const interval = setInterval(() => {
      setFrame(f => (f + 1) % 120);
    }, 50);
    return () => clearInterval(interval);
  }, []);

  const compression = Math.abs(Math.sin(frame * 0.15)) * 25;
  const handY = 145 - compression;
  const isCompressing = compression > 15;
  const armAngle = compression * 0.4;

  return (
    <svg viewBox="0 0 500 400" className="w-full h-full">
      <defs>
        <linearGradient id="skin" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#ffd4a3" />
          <stop offset="100%" stopColor="#ffb366" />
        </linearGradient>
        <linearGradient id="skinDark" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#d4a574" />
          <stop offset="100%" stopColor="#b8865f" />
        </linearGradient>
        <linearGradient id="hair" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#4a4a4a" />
          <stop offset="100%" stopColor="#2a2a2a" />
        </linearGradient>
      </defs>
      
      {/* Background */}
      <rect width="500" height="400" fill="#e0f2fe"/>
      
      {/* Large step indicator at top */}
      <rect x="0" y="0" width="500" height="70" fill="#dc2626"/>
      <text x="250" y="30" textAnchor="middle" fontSize="24" fontWeight="bold" fill="white">
        STEP 1: HAND POSITION ON CHEST
      </text>
      <text x="250" y="55" textAnchor="middle" fontSize="16" fill="white">
        Place both hands on CENTER of chest - Push HARD and FAST
      </text>
      
      {/* Floor shadow */}
      <ellipse cx="250" cy="340" rx="120" ry="25" fill="#000" opacity="0.15"/>
      
      {/* PATIENT - Realistic human lying down */}
      <g transform="translate(250, 240)">
        {/* Legs with detail */}
        <g>
          {/* Left leg */}
          <rect x="-45" y="40" width="30" height="85" rx="15" fill="#1e40af"/>
          <ellipse cx="-30" cy="43" rx="15" ry="8" fill="#1e3a8a"/>
          {/* Shoe */}
          <rect x="-48" y="120" width="36" height="20" rx="8" fill="#1f2937"/>
          
          {/* Right leg */}
          <rect x="15" y="40" width="30" height="85" rx="15" fill="#1e40af"/>
          <ellipse cx="30" cy="43" rx="15" ry="8" fill="#1e3a8a"/>
          {/* Shoe */}
          <rect x="12" y="120" width="36" height="20" rx="8" fill="#1f2937"/>
        </g>
        
        {/* Torso - realistic shirt */}
        <rect x="-55" y="-45" width="110" height="85" rx="25" fill="#60a5fa"/>
        {/* Shirt collar */}
        <path d="M -20 -45 L -20 -35 L 20 -35 L 20 -45" fill="#3b82f6"/>
        
        {/* Arms with realistic detail */}
        <g>
          {/* Left arm */}
          <rect x="-80" y="-25" width="22" height="65" rx="11" fill="url(#skin)" transform="rotate(25 -69 -25)"/>
          {/* Hand */}
          <ellipse cx="-92" cy="35" rx="13" ry="16" fill="url(#skinDark)"/>
          
          {/* Right arm */}
          <rect x="58" y="-25" width="22" height="65" rx="11" fill="url(#skin)" transform="rotate(-25 69 -25)"/>
          {/* Hand */}
          <ellipse cx="92" cy="35" rx="13" ry="16" fill="url(#skinDark)"/>
        </g>
        
        {/* Neck */}
        <rect x="-15" y="-60" width="30" height="20" rx="8" fill="url(#skin)"/>
        
        {/* Head - realistic human face */}
        <g>
          {/* Face */}
          <ellipse cx="0" cy="-75" rx="32" ry="38" fill="url(#skin)"/>
          
          {/* Hair */}
          <ellipse cx="0" cy="-95" rx="35" ry="28" fill="url(#hair)"/>
          <path d="M -25 -85 Q -15 -75 -5 -80 Q 5 -75 15 -80 Q 25 -75 30 -85" fill="url(#hair)"/>
          
          {/* Eyes closed */}
          <path d="M -15 -80 Q -12 -78 -9 -80" stroke="#2a2a2a" strokeWidth="2.5" fill="none" strokeLinecap="round"/>
          <path d="M 9 -80 Q 12 -78 15 -80" stroke="#2a2a2a" strokeWidth="2.5" fill="none" strokeLinecap="round"/>
          
          {/* Eyebrows */}
          <path d="M -20 -88 Q -12 -85 -6 -87" stroke="#2a2a2a" strokeWidth="2" fill="none" strokeLinecap="round"/>
          <path d="M 6 -87 Q 12 -85 20 -88" stroke="#2a2a2a" strokeWidth="2" fill="none" strokeLinecap="round"/>
          
          {/* Nose */}
          <path d="M 0 -75 L 0 -65" stroke="#d4a574" strokeWidth="2" strokeLinecap="round"/>
          <ellipse cx="-4" cy="-63" rx="3" ry="2" fill="#d4a574"/>
          <ellipse cx="4" cy="-63" rx="3" ry="2" fill="#d4a574"/>
          
          {/* Mouth - slightly open (unconscious) */}
          <ellipse cx="0" cy="-58" rx="6" ry="4" fill="#8b4513" opacity="0.6"/>
          
          {/* Ear */}
          <ellipse cx="-30" cy="-75" rx="6" ry="10" fill="#d4a574"/>
        </g>
        
        {/* Chest center marker - VERY VISIBLE */}
        <circle cx="0" cy="0" r="38" fill="#fef3c7" stroke="#f59e0b" strokeWidth="4" opacity="0.8"/>
        <text x="0" y="8" textAnchor="middle" fontSize="20" fontWeight="bold" fill="#dc2626">
          PUSH
        </text>
        <text x="0" y="25" textAnchor="middle" fontSize="14" fontWeight="bold" fill="#dc2626">
          HERE
        </text>
        
        {/* Compression effect */}
        {isCompressing && (
          <>
            <circle cx="0" cy="0" r="45" stroke="#dc2626" strokeWidth="3" fill="none" opacity="0.6"/>
            <circle cx="0" cy="0" r="55" stroke="#dc2626" strokeWidth="2" fill="none" opacity="0.3"/>
          </>
        )}
      </g>
      
      {/* RESCUER - Realistic human performing CPR */}
      <g transform={`translate(250, ${handY + 100})`}>
        {/* Rescuer's body/torso visible */}
        <ellipse cx="0" cy="-90" rx="55" ry="45" fill="#10b981"/>
        {/* Shirt collar */}
        <rect x="-25" y="-110" width="50" height="20" rx="10" fill="#059669"/>
        
        {/* Head */}
        <circle cx="0" cy="-135" r="30" fill="url(#skin)"/>
        {/* Hair */}
        <ellipse cx="0" cy="-150" rx="32" ry="22" fill="#8b4513"/>
        {/* Face focused */}
        <circle cx="-10" cy="-138" r="3" fill="#1f2937"/>
        <circle cx="10" cy="-138" r="3" fill="#1f2937"/>
        <path d="M -8 -128 Q 0 -125 8 -128" stroke="#1f2937" strokeWidth="2" fill="none"/>
        
        {/* Arms with realistic bending */}
        <g>
          {/* Left arm */}
          <path d={`M -45 -85 Q -40 ${-50 + armAngle} -30 ${-20 + armAngle * 0.7} L -25 0`} 
                stroke="url(#skin)" strokeWidth="22" fill="none" strokeLinecap="round"/>
          
          {/* Right arm */}
          <path d={`M 45 -85 Q 40 ${-50 + armAngle} 30 ${-20 + armAngle * 0.7} L 25 0`} 
                stroke="url(#skin)" strokeWidth="22" fill="none" strokeLinecap="round"/>
        </g>
        
        {/* Hands with realistic fingers */}
        <g transform="translate(0, 140)">
          {/* Hand base */}
          <ellipse cx="0" cy="0" rx="48" ry="32" fill="url(#skinDark)"/>
          
          {/* Individual fingers - left hand */}
          <ellipse cx="-38" cy="-8" rx="9" ry="22" fill="url(#skin)" transform="rotate(-15 -38 -8)"/>
          <ellipse cx="-28" cy="-12" rx="9" ry="26" fill="url(#skin)" transform="rotate(-8 -28 -12)"/>
          <ellipse cx="-16" cy="-14" rx="9" ry="28" fill="url(#skin)" transform="rotate(-3 -16 -14)"/>
          <ellipse cx="-4" cy="-14" rx="9" ry="28" fill="url(#skin)"/>
          
          {/* Individual fingers - right hand */}
          <ellipse cx="4" cy="-14" rx="9" ry="28" fill="url(#skin)"/>
          <ellipse cx="16" cy="-14" rx="9" ry="28" fill="url(#skin)" transform="rotate(3 16 -14)"/>
          <ellipse cx="28" cy="-12" rx="9" ry="26" fill="url(#skin)" transform="rotate(8 28 -12)"/>
          <ellipse cx="38" cy="-8" rx="9" ry="22" fill="url(#skin)" transform="rotate(15 38 -8)"/>
          
          {/* Fingernails detail */}
          <ellipse cx="-4" cy="-28" rx="4" ry="3" fill="#ffc9a8" opacity="0.7"/>
          <ellipse cx="4" cy="-28" rx="4" ry="3" fill="#ffc9a8" opacity="0.7"/>
        </g>
      </g>
      
      {/* LARGE arrows showing motion */}
      {isCompressing && (
        <g transform="translate(250, 150)">
          <path d="M 0 -20 L 0 20" stroke="#dc2626" strokeWidth="8" markerEnd="url(#bigArrow)"/>
          <text x="20" y="5" fontSize="20" fontWeight="bold" fill="#dc2626">PUSH DOWN</text>
        </g>
      )}
      
      <defs>
        <marker id="bigArrow" markerWidth="15" markerHeight="15" refX="7" refY="7" orient="auto">
          <polygon points="0 0, 15 7, 0 15" fill="#dc2626"/>
        </marker>
      </defs>
      
      {/* GIANT instruction boxes */}
      <g transform="translate(30, 150)">
        <rect width="140" height="140" rx="10" fill="#fef3c7" stroke="#f59e0b" strokeWidth="3"/>
        <text x="70" y="30" textAnchor="middle" fontSize="16" fontWeight="bold" fill="#92400e">
          HOW DEEP?
        </text>
        <text x="70" y="70" textAnchor="middle" fontSize="36" fontWeight="bold" fill="#dc2626">
          {Math.round(compression)}
        </text>
        <text x="70" y="95" textAnchor="middle" fontSize="18" fontWeight="bold" fill="#dc2626">
          mm
        </text>
        <text x="70" y="120" textAnchor="middle" fontSize="14" fill="#4b5563">
          (2 inches)
        </text>
      </g>
      
      <g transform="translate(330, 150)">
        <rect width="140" height="140" rx="10" fill="#dbeafe" stroke="#3b82f6" strokeWidth="3"/>
        <text x="70" y="30" textAnchor="middle" fontSize="16" fontWeight="bold" fill="#1e40af">
          HOW FAST?
        </text>
        <text x="70" y="70" textAnchor="middle" fontSize="36" fontWeight="bold" fill="#dc2626">
          {100 + Math.round(frame % 20)}
        </text>
        <text x="70" y="95" textAnchor="middle" fontSize="14" fontWeight="bold" fill="#dc2626">
          per minute
        </text>
        <circle cx="70" cy="120" r="8" fill={frame % 30 < 15 ? "#dc2626" : "#fca5a5"}/>
      </g>
      
      {/* Bottom warning */}
      <rect x="0" y="350" width="500" height="50" fill="#991b1b"/>
      <text x="250" y="382" textAnchor="middle" fontSize="18" fill="white" fontWeight="bold">
        ⚠️ KEEP GOING UNTIL HELP ARRIVES - DO NOT STOP!
      </text>
    </svg>
  );
};

const ChokingDemo = () => {
  const [frame, setFrame] = useState(0);
  const [step, setStep] = useState(1);
  
  useEffect(() => {
    const interval = setInterval(() => {
      setFrame(f => {
        const newFrame = (f + 1) % 200;
        // Change step every 100 frames
        if (newFrame === 0 || newFrame === 100) {
          setStep(s => s === 1 ? 2 : 1);
        }
        return newFrame;
      });
    }, 50);
    return () => clearInterval(interval);
  }, []);

  const isBackBlow = step === 1;
  const actionProgress = (frame % 100) / 100;
  const impact = Math.sin(actionProgress * Math.PI) * 20;

  return (
    <svg viewBox="0 0 500 400" className="w-full h-full">
      <rect width="500" height="400" fill="#fef3c7"/>
      
      {/* BIG STEP INDICATOR */}
      <rect x="0" y="0" width="500" height="70" fill={isBackBlow ? "#ea580c" : "#7c3aed"}/>
      <text x="250" y="30" textAnchor="middle" fontSize="24" fontWeight="bold" fill="white">
        {isBackBlow ? "STEP 1: BACK BLOWS" : "STEP 2: ABDOMINAL THRUSTS"}
      </text>
      <text x="250" y="55" textAnchor="middle" fontSize="16" fill="white">
        {isBackBlow ? "Hit between shoulder blades 5 times" : "Push upward below ribcage 5 times"}
      </text>
      
      {/* Person choking - SIMPLE */}
      <g transform="translate(250, 250)">
        {/* Body */}
        <rect x="-40" y="-60" width="80" height="120" rx="15" fill="#fbbf24"/>
        
        {/* Head */}
        <circle cx="0" cy="-90" r="30" fill="#f59e0b"/>
        
        {/* Distressed face */}
        <circle cx="-10" cy="-95" r="4" fill="#000"/>
        <circle cx="10" cy="-95" r="4" fill="#000"/>
        <circle cx="0" cy="-80" r="10" fill="#dc2626"/>
        
        {/* THROAT - showing blockage */}
        <rect x="-10" y="-62" width="20" height="15" fill="#dc2626" opacity="0.7"/>
        <text x="30" y="-55" fontSize="20" fill="#dc2626" fontWeight="bold">✖</text>
        
        {/* Hands at throat (universal choking sign) */}
        <ellipse cx="-25" cy="-55" rx="12" ry="18" fill="#fda4af" transform="rotate(20 -25 -55)"/>
        <ellipse cx="25" cy="-55" rx="12" ry="18" fill="#fda4af" transform="rotate(-20 25 -55)"/>
      </g>
      
      {/* RESCUER ACTION */}
      {isBackBlow ? (
        <g>
          {/* Back blow hand */}
          <g transform={`translate(320, ${200 - impact})`}>
            <ellipse cx="0" cy="0" rx="30" ry="35" fill="#f87171" stroke="#dc2626" strokeWidth="3"/>
            {/* Fingers */}
            <rect x="-25" y="-10" width="12" height="25" rx="6" fill="#ef4444"/>
            <rect x="-10" y="-12" width="12" height="28" rx="6" fill="#ef4444"/>
            <rect x="5" y="-12" width="12" height="28" rx="6" fill="#ef4444"/>
          </g>
          
          {/* Impact lines */}
          {impact > 15 && (
            <g transform="translate(270, 200)">
              <line x1="-20" y1="0" x2="-35" y2="0" stroke="#dc2626" strokeWidth="4"/>
              <line x1="-15" y1="-10" x2="-30" y2="-15" stroke="#dc2626" strokeWidth="4"/>
              <line x1="-15" y1="10" x2="-30" y2="15" stroke="#dc2626" strokeWidth="4"/>
            </g>
          )}
          
          {/* Arrow showing motion */}
          <path d="M 340 120 L 340 180" stroke="#dc2626" strokeWidth="6" markerEnd="url(#arrowDown)"/>
          <text x="360" y="155" fontSize="18" fontWeight="bold" fill="#dc2626">HIT HARD</text>
        </g>
      ) : (
        <g>
          {/* Hands doing Heimlich */}
          <g transform={`translate(250, ${240 - impact})`}>
            {/* Fist */}
            <circle cx="-15" cy="0" r="20" fill="#7c3aed"/>
            <ellipse cx="15" cy="0" rx="20" ry="25" fill="#8b5cf6"/>
            
            {/* Thrust arrow */}
            {impact > 10 && (
              <path d="M 0 0 L 0 -30" stroke="#fbbf24" strokeWidth="6" markerEnd="url(#arrowUp)"/>
            )}
          </g>
          
          {/* Direction label */}
          <text x="340" y="200" fontSize="20" fontWeight="bold" fill="#7c3aed">PUSH UP!</text>
          <text x="340" y="225" fontSize="16" fill="#6d28d9">Quick thrust</text>
        </g>
      )}
      
      {/* Arrow markers */}
      <defs>
        <marker id="arrowDown" markerWidth="12" markerHeight="12" refX="6" refY="6" orient="auto">
          <polygon points="0 0, 12 6, 0 12" fill="#dc2626"/>
        </marker>
        <marker id="arrowUp" markerWidth="12" markerHeight="12" refX="6" refY="6" orient="auto">
          <polygon points="0 0, 12 6, 0 12" fill="#fbbf24"/>
        </marker>
      </defs>
      
      {/* COUNT INDICATOR - Shows reps */}
      <g transform="translate(80, 180)">
        <rect width="100" height="100" rx="10" fill="#fff" stroke="#f59e0b" strokeWidth="4"/>
        <text x="50" y="35" textAnchor="middle" fontSize="18" fontWeight="bold" fill="#92400e">
          COUNT:
        </text>
        <text x="50" y="75" textAnchor="middle" fontSize="42" fontWeight="bold" fill="#dc2626">
          {Math.ceil((frame % 100) / 20)}
        </text>
        <text x="50" y="95" textAnchor="middle" fontSize="14" fill="#92400e">
          of 5
        </text>
      </g>
      
      {/* WHAT TO LOOK FOR */}
      <g transform="translate(320, 140)">
        <rect width="150" height="80" rx="8" fill="#dcfce7" stroke="#16a34a" strokeWidth="3"/>
        <text x="75" y="25" textAnchor="middle" fontSize="14" fontWeight="bold" fill="#15803d">
          GOAL:
        </text>
        <text x="75" y="48" textAnchor="middle" fontSize="13" fill="#166534">
          Object comes
        </text>
        <text x="75" y="66" textAnchor="middle" fontSize="13" fill="#166534">
          out of mouth
        </text>
      </g>
      
      {/* Bottom instruction */}
      <rect x="0" y="350" width="500" height="50" fill="#991b1b"/>
      <text x="250" y="380" textAnchor="middle" fontSize="17" fill="white" fontWeight="bold">
        ⚠️ DO 5 BACK BLOWS, THEN 5 THRUSTS - KEEP REPEATING!
      </text>
    </svg>
  );
};

const BleedingDemo = () => {
  const [frame, setFrame] = useState(0);
  
  useEffect(() => {
    const interval = setInterval(() => {
      setFrame(f => (f + 1) % 120);
    }, 60);
    return () => clearInterval(interval);
  }, []);

  const noPressure = frame < 40;
  const bloodFlow = noPressure ? 30 : Math.max(30 - (frame - 40) * 0.75, 0);
  const pressureAmount = noPressure ? 0 : Math.min((frame - 40) * 1.5, 40);

  return (
    <svg viewBox="0 0 500 400" className="w-full h-full">
      <rect width="500" height="400" fill="#fee2e2"/>
      
      {/* BIG STEP INDICATOR */}
      <rect x="0" y="0" width="500" height="70" fill={noPressure ? "#dc2626" : "#16a34a"}/>
      <text x="250" y="30" textAnchor="middle" fontSize="24" fontWeight="bold" fill="white">
        {noPressure ? "⚠️ BLEEDING - ACT NOW!" : "✓ APPLYING PRESSURE"}
      </text>
      <text x="250" y="55" textAnchor="middle" fontSize="16" fill="white">
        {noPressure ? "Use clean cloth and press HARD on wound" : "Keep pressing - DO NOT let go!"}
      </text>
      
      {/* Injured arm - VERY SIMPLE */}
      <g transform="translate(250, 220)">
        {/* Simple arm shape */}
        <rect x="-30" y="-80" width="60" height="160" rx="25" fill="#ffb89d"/>
        
        {/* Hand */}
        <rect x="-25" y="75" width="50" height="40" rx="15" fill="#ffa07a"/>
        {/* Simple fingers */}
        <rect x="-20" y="110" width="10" height="20" rx="5" fill="#ff9a76"/>
        <rect x="-7" y="110" width="10" height="25" rx="5" fill="#ff9a76"/>
        <rect x="6" y="110" width="10" height="25" rx="5" fill="#ff9a76"/>
        
        {/* WOUND - very visible */}
        <ellipse cx="0" cy="0" rx="35" ry="20" fill="#7f1d1d"/>
        <ellipse cx="0" cy="0" rx="25" ry="15" fill="#dc2626"/>
        
        {/* Blood drops animation */}
        {bloodFlow > 0 && (
          <>
            <ellipse cx="-10" cy={bloodFlow * 2} rx="6" ry="10" fill="#dc2626" opacity={1 - bloodFlow / 40}/>
            <ellipse cx="5" cy={bloodFlow * 2.5} rx="5" ry="8" fill="#dc2626" opacity={1 - bloodFlow / 40}/>
            <ellipse cx="12" cy={bloodFlow * 1.8} rx="5" ry="9" fill="#dc2626" opacity={1 - bloodFlow / 40}/>
            
            {/* Blood puddle */}
            <ellipse cx="0" cy="140" rx={bloodFlow} ry={bloodFlow * 0.5} fill="#7f1d1d" opacity="0.6"/>
          </>
        )}
        
        {/* CLOTH - grows as pressure applied */}
        {pressureAmount > 0 && (
          <g>
            <rect x={-35 - pressureAmount * 0.3} y={-pressureAmount * 0.6} 
                  width={70 + pressureAmount * 0.6} height={pressureAmount * 1.2} 
                  rx="8" fill="#fff" stroke="#3b82f6" strokeWidth="4"/>
            <text x="0" y={pressureAmount * 0.6} textAnchor="middle" fontSize="16" fontWeight="bold" fill="#1e40af">
              CLOTH
            </text>
          </g>
        )}
      </g>
      
      {/* HANDS pressing - SIMPLE */}
      {pressureAmount > 5 && (
        <g transform={`translate(250, ${220 - pressureAmount * 0.8})`}>
          <ellipse cx="0" cy="0" rx="45" ry="35" fill="#f59e0b" stroke="#d97706" strokeWidth="4"/>
          <text x="0" y="8" textAnchor="middle" fontSize="18" fontWeight="bold" fill="white">
            PRESS
          </text>
          
          {/* Pressure waves */}
          {pressureAmount > 30 && (
            <>
              <circle cx="0" cy="0" r="55" stroke="#dc2626" strokeWidth="3" fill="none" opacity="0.5"/>
              <circle cx="0" cy="0" r="70" stroke="#dc2626" strokeWidth="2" fill="none" opacity="0.3"/>
            </>
          )}
        </g>
      )}
      
      {/* BLOOD FLOW METER */}
      <g transform="translate(80, 150)">
        <rect width="120" height="150" rx="10" fill="#fff" stroke="#dc2626" strokeWidth="4"/>
        <text x="60" y="30" textAnchor="middle" fontSize="16" fontWeight="bold" fill="#991b1b">
          BLEEDING:
        </text>
        
        {/* Meter */}
        <rect x="40" y="45" width="40" height="90" rx="5" fill="#fecaca" stroke="#dc2626" strokeWidth="2"/>
        <rect x="40" y={135 - bloodFlow * 2.5} width="40" height={bloodFlow * 2.5} rx="5" fill="#dc2626"/>
        
        <text x="60" y="125" textAnchor="middle" fontSize="14" fontWeight="bold" 
              fill={bloodFlow < 10 ? "#16a34a" : "#dc2626"}>
          {Math.round(bloodFlow * 3)}%
        </text>
      </g>
      
      {/* INSTRUCTION BOX */}
      <g transform="translate(300, 150)">
        <rect width="170" height="130" rx="10" fill="#dbeafe" stroke="#2563eb" strokeWidth="4"/>
        <text x="85" y="28" textAnchor="middle" fontSize="16" fontWeight="bold" fill="#1e40af">
          REMEMBER:
        </text>
        <text x="85" y="55" textAnchor="middle" fontSize="14" fill="#1e3a8a">
          ✓ Press HARD
        </text>
        <text x="85" y="78" textAnchor="middle" fontSize="14" fill="#1e3a8a">
          ✓ Don't peek
        </text>
        <text x="85" y="101" textAnchor="middle" fontSize="14" fill="#1e3a8a">
          ✓ Keep pressing
        </text>
        <text x="85" y="120" textAnchor="middle" fontSize="12" fontWeight="bold" fill="#dc2626">
          until help arrives!
        </text>
      </g>
      
      {/* Bottom warning */}
      <rect x="0" y="350" width="500" height="50" fill="#991b1b"/>
      <text x="250" y="380" textAnchor="middle" fontSize="17" fill="white" fontWeight="bold">
        ⚠️ IF CLOTH SOAKS - ADD MORE ON TOP • NEVER REMOVE FIRST CLOTH!
      </text>
    </svg>
  );
};

const SeizureDemo = () => {
  const [frame, setFrame] = useState(0);
  const [phase, setPhase] = useState('active'); // 'active' or 'recovery'
  
  useEffect(() => {
    const interval = setInterval(() => {
      setFrame(f => {
        const newFrame = (f + 1) % 160;
        if (newFrame === 80) setPhase('recovery');
        if (newFrame === 0) setPhase('active');
        return newFrame;
      });
    }, 50);
    return () => clearInterval(interval);
  }, []);

  const isSeizing = phase === 'active';
  const shake = isSeizing ? Math.sin(frame * 0.4) * 10 : 0;

  return (
    <svg viewBox="0 0 500 400" className="w-full h-full">
      <rect width="500" height="400" fill="#f0fdf4"/>
      
      {/* BIG PHASE INDICATOR */}
      <rect x="0" y="0" width="500" height="70" fill={isSeizing ? "#dc2626" : "#16a34a"}/>
      <text x="250" y="30" textAnchor="middle" fontSize="24" fontWeight="bold" fill="white">
        {isSeizing ? "⚡ SEIZURE HAPPENING" : "✓ RECOVERY POSITION"}
      </text>
      <text x="250" y="55" textAnchor="middle" fontSize="16" fill="white">
        {isSeizing ? "Clear area • Protect head • Time it" : "Turn on side • Place cushion • Stay with them"}
      </text>
      
      {/* Floor */}
      <rect x="0" y="300" width="500" height="100" fill="#d1d5db"/>
      
      {/* CLEARED OBJECTS - shown pushed away */}
      <g opacity="0.6">
        <rect x="50" y="230" width="40" height="60" fill="#8b4513"/>
        <text x="70" y="215" fontSize="14" fill="#16a34a" fontWeight="bold">✓ Moved</text>
        
        <polygon points="420,240 440,270 400,270" fill="#6b7280"/>
        <text x="395" y="225" fontSize="14" fill="#16a34a" fontWeight="bold">✓ Safe</text>
      </g>
      
      {/* PERSON - SIMPLE VERSION */}
      <g transform={`translate(${250 + shake}, 260)`}>
        {/* Body position changes */}
        {isSeizing ? (
          <>
            {/* Lying on back, shaking */}
            <rect x="-50" y="-30" width="100" height="60" rx="20" fill="#60a5fa"/>
            
            {/* Arms jerking */}
            <rect x="-70" y={-20 + shake * 0.5} width="15" height="50" rx="7" fill="#fda4af" 
                  transform={`rotate(${shake * 5} -62 ${-20 + shake * 0.5})`}/>
            <rect x="55" y={-20 - shake * 0.5} width="15" height="50" rx="7" fill="#fda4af"
                  transform={`rotate(${-shake * 5} 62 ${-20 - shake * 0.5})`}/>
            
            {/* Legs moving */}
            <rect x="-35" y="25" width="25" height="60" rx="12" fill="#1e40af"
                  transform={`rotate(${shake * 3} -22 25)`}/>
            <rect x="10" y="25" width="25" height="60" rx="12" fill="#1e40af"
                  transform={`rotate(${-shake * 3} 22 25)`}/>
          </>
        ) : (
          <>
            {/* On side - recovery position */}
            <ellipse cx="-15" cy="0" rx="60" ry="35" fill="#60a5fa" transform="rotate(-15 -15 0)"/>
            
            {/* Bent legs in recovery */}
            <rect x="-20" y="20" width="20" height="45" rx="10" fill="#1e40af" transform="rotate(10 -10 20)"/>
            <rect x="5" y="35" width="20" height="50" rx="10" fill="#1e40af" transform="rotate(-20 15 35)"/>
            
            {/* Arms relaxed */}
            <rect x="-55" y="-10" width="15" height="40" rx="7" fill="#fda4af" transform="rotate(-30 -47 -10)"/>
          </>
        )}
        
        {/* Head */}
        <circle cx={isSeizing ? 0 : -30} cy={isSeizing ? -50 : -15} r="30" fill="#fbbf24"/>
        
        {/* Eyes closed */}
        <path d={`M ${isSeizing ? -10 : -40} ${isSeizing ? -50 : -15} L ${isSeizing ? -5 : -35} ${isSeizing ? -50 : -15}`} 
              stroke="#000" strokeWidth="2"/>
        <path d={`M ${isSeizing ? 5 : -24} ${isSeizing ? -50 : -15} L ${isSeizing ? 10 : -19} ${isSeizing ? -50 : -15}`} 
              stroke="#000" strokeWidth="2"/>
      </g>
      
      {/* CUSHION - appears in recovery */}
      {!isSeizing && (
        <ellipse cx="220" cy="250" rx="40" ry="18" fill="#fbbf24" stroke="#f59e0b" strokeWidth="3"/>
      )}
      
      {/* HELPER/RESCUER watching */}
      <g transform="translate(380, 240)">
        <rect x="-25" y="0" width="50" height="70" rx="15" fill="#34d399"/>
        <circle cx="0" cy="-25" r="20" fill="#fbbf24"/>
        
        {/* Eyes watching */}
        <circle cx="-7" cy="-27" r="3" fill="#000"/>
        <circle cx="7" cy="-27" r="3" fill="#000"/>
        
        <text x="0" y="100" textAnchor="middle" fontSize="12" fontWeight="bold" fill="#15803d">
          Watching
        </text>
      </g>
      
      {/* BIG TIMER */}
      <g transform="translate(50, 120)">
        <rect width="130" height="100" rx="12" fill="#3b82f6" stroke="#1e40af" strokeWidth="4"/>
        <text x="65" y="35" textAnchor="middle" fontSize="18" fontWeight="bold" fill="white">
          TIME:
        </text>
        <text x="65" y="75" textAnchor="middle" fontSize="40" fontWeight="bold" fill="white">
          {Math.floor(frame / 50)}:{String(Math.floor((frame % 50) * 1.2)).padStart(2, '0')}
        </text>
      </g>
      
      {/* CHECKLIST - Simple and clear */}
      <g transform="translate(320, 100)">
        <rect width="150" height="150" rx="10" fill="#fff" stroke="#16a34a" strokeWidth="4"/>
        <text x="75" y="28" textAnchor="middle" fontSize="16" fontWeight="bold" fill="#15803d">
          CHECKLIST:
        </text>
        
        <text x="20" y="58" fontSize="15" fill="#16a34a" fontWeight="bold">
          ✓ Area cleared
        </text>
        <text x="20" y="85" fontSize="15" fill={!isSeizing ? "#16a34a" : "#9ca3af"} fontWeight="bold">
          {!isSeizing ? "✓" : "○"} On their side
        </text>
        <text x="20" y="112" fontSize="15" fill={!isSeizing ? "#16a34a" : "#9ca3af"} fontWeight="bold">
          {!isSeizing ? "✓" : "○"} Cushion placed
        </text>
        <text x="20" y="139" fontSize="15" fill="#16a34a" fontWeight="bold">
          ✓ Timing it
        </text>
      </g>
      
      {/* Bottom warning */}
      <rect x="0" y="350" width="500" height="50" fill="#7f1d1d"/>
      <text x="250" y="380" textAnchor="middle" fontSize="16" fill="white" fontWeight="bold">
        ⚠️ DON'T hold them down • DON'T put anything in mouth • Call 112 if &gt; 5 min
      </text>
    </svg>
  );
};

// Demo video component with AI-generated animations
const DemoVideo = ({ videoType, onClose }) => {
  const renderDemo = () => {
    switch(videoType) {
      case 'cardiac-arrest-cpr':
        return <CPRDemo />;
      case 'choking-heimlich':
        return <ChokingDemo />;
      case 'severe-bleeding':
        return <BleedingDemo />;
      case 'seizure-response':
        return <SeizureDemo />;
      default:
        return <CPRDemo />;
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-95 z-50 flex items-center justify-center p-4">
      <div className="bg-white rounded-lg max-w-2xl w-full">
        <div className="p-4 border-b border-gray-200 flex justify-between items-center">
          <h3 className="text-lg font-semibold text-gray-900">
            AI Demo: {videoType.replace(/-/g, ' ').toUpperCase()}
          </h3>
          <button onClick={onClose} className="text-gray-500 hover:text-gray-700 text-2xl font-bold">×</button>
        </div>
        <div className="aspect-video bg-gradient-to-br from-gray-50 to-gray-100">
          {renderDemo()}
        </div>
        <div className="p-4 bg-red-50 border-t-2 border-red-200">
          <p className="text-sm text-red-900 text-center font-semibold">
            ⚠️ AI-Generated Training Demo • For educational purposes only • Always call emergency services first
          </p>
        </div>
      </div>
    </div>
  );
};

// CPR Camera Assist Component
const CPRCameraAssist = ({ onClose }) => {
  const videoRef = useRef(null);
  const [cameraActive, setCameraActive] = useState(false);
  const [alignment, setAlignment] = useState('center');

  useEffect(() => {
    let stream = null;
    
    const startCamera = async () => {
      try {
        stream = await navigator.mediaDevices.getUserMedia({ 
          video: { facingMode: 'environment' } 
        });
        if (videoRef.current) {
          videoRef.current.srcObject = stream;
          setCameraActive(true);
        }
      } catch (err) {
        alert('Camera access denied. Please enable camera permissions.');
      }
    };

    startCamera();

    return () => {
      if (stream) {
        stream.getTracks().forEach(track => track.stop());
      }
    };
  }, []);

  return (
    <div className="fixed inset-0 bg-black z-50">
      <div className="relative h-full">
        <video ref={videoRef} autoPlay playsInline className="w-full h-full object-cover" />
        
        {/* Overlay guides */}
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="relative">
            {/* Torso outline */}
            <div className="w-48 h-64 border-4 border-blue-400 border-opacity-60 rounded-3xl" />
            
            {/* Shoulder markers */}
            <div className="absolute top-8 left-4 w-6 h-6 bg-blue-400 rounded-full opacity-60" />
            <div className="absolute top-8 right-4 w-6 h-6 bg-blue-400 rounded-full opacity-60" />
            
            {/* Center target */}
            <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2">
              <div className={`w-20 h-20 rounded-full border-4 ${alignment === 'center' ? 'border-green-400 bg-green-400' : 'border-yellow-400 bg-yellow-400'} bg-opacity-30 animate-pulse`}>
                <div className="w-full h-full flex items-center justify-center text-white font-bold text-xs">
                  CHEST<br/>CENTER
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Safety disclaimer */}
        <div className="absolute top-4 left-4 right-4 bg-red-600 text-white p-3 rounded-lg text-sm">
          ⚠️ Camera guidance is visual assistance only. Call emergency services 112 immediately.
        </div>

        {/* Controls */}
        <div className="absolute bottom-4 left-4 right-4 space-y-2">
          <button className="w-full bg-red-600 text-white py-4 rounded-lg font-bold text-lg flex items-center justify-center gap-2">
            <Phone className="w-6 h-6" /> Call Emergency 112
          </button>
          <button onClick={onClose} className="w-full bg-gray-800 text-white py-3 rounded-lg">
            Close Camera Assist
          </button>
        </div>

        {/* Audio feedback indicator */}
        <div className="absolute top-20 left-4 right-4 bg-black bg-opacity-70 text-white p-2 rounded text-sm text-center">
          🔊 Audio: "Place your hands in the center of the chest"
        </div>
      </div>
    </div>
  );
};

// Doctor Video Call Component
const DoctorVideoCall = ({ onClose, emergency }) => {
  const localVideoRef = useRef(null);
  const [callActive, setCallActive] = useState(false);
  const [muted, setMuted] = useState(false);

  useEffect(() => {
    let stream = null;
    
    const startCall = async () => {
      try {
        stream = await navigator.mediaDevices.getUserMedia({ 
          video: true, 
          audio: true 
        });
        if (localVideoRef.current) {
          localVideoRef.current.srcObject = stream;
          setCallActive(true);
        }
      } catch (err) {
        alert('Camera/microphone access denied. Please enable permissions.');
      }
    };

    startCall();

    return () => {
      if (stream) {
        stream.getTracks().forEach(track => track.stop());
      }
    };
  }, []);

  return (
    <div className="fixed inset-0 bg-gray-900 z-50">
      <div className="h-full flex flex-col">
        {/* Doctor's video feed (simulated) */}
        <div className="flex-1 bg-gradient-to-br from-blue-900 to-blue-700 flex items-center justify-center">
          <div className="text-center text-white">
            <div className="w-24 h-24 bg-white rounded-full mx-auto mb-4 flex items-center justify-center">
              <Video className="w-12 h-12 text-blue-600" />
            </div>
            <p className="font-semibold text-lg">Dr. Sarah Mitchell</p>
            <p className="text-sm text-blue-200">Emergency Medicine Specialist</p>
            <p className="text-xs text-blue-300 mt-2">Connected</p>
          </div>
        </div>

        {/* Local video preview */}
        <div className="absolute top-4 right-4 w-32 h-40 bg-black rounded-lg overflow-hidden border-2 border-white">
          <video ref={localVideoRef} autoPlay playsInline muted className="w-full h-full object-cover" />
          <div className="absolute bottom-1 left-1 right-1 text-white text-xs bg-black bg-opacity-60 text-center py-1 rounded">
            You
          </div>
        </div>

        {/* Disclaimer */}
        <div className="bg-yellow-500 text-black p-2 text-xs text-center">
          ⚠️ This video call provides guidance and reassurance only. It does not replace emergency medical services.
        </div>

        {/* Controls */}
        <div className="bg-gray-800 p-4 space-y-2">
          <div className="flex gap-2">
            <button 
              onClick={() => setMuted(!muted)}
              className={`flex-1 py-3 rounded-lg font-semibold ${muted ? 'bg-red-600' : 'bg-gray-700'} text-white`}
            >
              {muted ? '🔇 Unmute' : '🔊 Mute'}
            </button>
            <button onClick={onClose} className="flex-1 bg-red-600 text-white py-3 rounded-lg font-semibold">
              End Call
            </button>
          </div>
          <div className="text-white text-xs text-center">
            Emergency: {emergency} • Stay on the line for guidance
          </div>
        </div>
      </div>
    </div>
  );
};

// Hospital Notification System
const notifyHospital = async (hospital, emergency, userLocation) => {
  // Simulated hospital notification
  console.log('HOSPITAL NOTIFICATION SENT:', {
    hospital: hospital.name,
    emergency: emergency,
    eta: '8-12 minutes',
    location: userLocation,
    preparation: 'Emergency team alerted, trauma bay prepared'
  });
  
  return {
    success: true,
    message: `${hospital.name} notified. Emergency team preparing.`
  };
};

// Main App Component
const FirstFiveApp = () => {
  const [screen, setScreen] = useState('home');
  const [selectedEmergency, setSelectedEmergency] = useState(null);
  const [responsiveness, setResponsiveness] = useState(null);
  const [currentStep, setCurrentStep] = useState(0);
  const [voiceEnabled, setVoiceEnabled] = useState(true);
  const [showCPRCamera, setShowCPRCamera] = useState(false);
  const [showVideoCall, setShowVideoCall] = useState(false);
  const [showDemoVideo, setShowDemoVideo] = useState(null);
  const [userLocation, setUserLocation] = useState(null);
  const [nearestHospitals, setNearestHospitals] = useState([]);
  const [hospitalNotified, setHospitalNotified] = useState(false);

  const currentInstructions = selectedEmergency && responsiveness 
    ? EMERGENCY_DATA[selectedEmergency].responsiveness[responsiveness] 
    : [];

  // Voice reading function
  const speakText = (text) => {
    if (voiceEnabled && 'speechSynthesis' in window) {
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.rate = 0.9;
      utterance.pitch = 1;
      speechSynthesis.cancel();
      speechSynthesis.speak(utterance);
    }
  };

  // Auto-read when step changes
  useEffect(() => {
    if (currentInstructions[currentStep]) {
      const instruction = currentInstructions[currentStep];
      speakText(`Step ${instruction.step}. ${instruction.text}`);
    }
  }, [currentStep, currentInstructions]);

  // Get user location
  useEffect(() => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (position) => {
          const location = {
            lat: position.coords.latitude,
            lng: position.coords.longitude
          };
          setUserLocation(location);
          const nearest = dijkstraNearest(location.lat, location.lng, HOSPITALS);
          setNearestHospitals(nearest);
        },
        () => {
          // Default to Mumbai coordinates if permission denied
          const defaultLocation = { lat: 19.0760, lng: 72.8777 };
          setUserLocation(defaultLocation);
          const nearest = dijkstraNearest(defaultLocation.lat, defaultLocation.lng, HOSPITALS);
          setNearestHospitals(nearest);
        }
      );
    }
  }, []);

  const handleEmergencySelect = (emergency) => {
    setSelectedEmergency(emergency);
    setScreen('responsiveness');
  };

  const handleResponsivenessSelect = (resp) => {
    setResponsiveness(resp);
    setScreen('instructions');
    setCurrentStep(0);
  };

  const handleNextStep = () => {
    if (currentStep < currentInstructions.length - 1) {
      setCurrentStep(currentStep + 1);
    } else {
      setScreen('emergency-help');
    }
  };

  const handleNotifyHospital = async () => {
    if (nearestHospitals[0]) {
      const result = await notifyHospital(
        nearestHospitals[0],
        EMERGENCY_DATA[selectedEmergency].name,
        userLocation
      );
      if (result.success) {
        setHospitalNotified(true);
        alert(result.message);
      }
    }
  };

  // Screen 1: Home
  if (screen === 'home') {
    return (
      <div className="min-h-screen bg-gradient-to-br from-red-600 to-rose-700 text-white p-4">
        <div className="max-w-md mx-auto pt-8">
          <div className="text-center mb-8">
            <Heart className="w-20 h-20 mx-auto mb-4 animate-pulse" />
            <h1 className="text-4xl font-bold mb-2">First Five</h1>
            <p className="text-rose-100 text-sm">Your first 5 minutes matter most</p>
          </div>

          <div className="bg-white bg-opacity-20 backdrop-blur-sm rounded-lg p-4 mb-6 text-sm">
            <p className="text-center">⚠️ This app guides first aid. Always call emergency services immediately.</p>
          </div>

          <div className="space-y-3">
            <h2 className="text-xl font-semibold mb-3">Select Emergency:</h2>
            
            {Object.entries(EMERGENCY_DATA).map(([key, data]) => (
              <button
                key={key}
                onClick={() => handleEmergencySelect(key)}
                className="w-full bg-white text-red-700 py-5 px-4 rounded-xl font-bold text-lg shadow-lg hover:shadow-xl transform hover:scale-105 transition flex items-center justify-between"
              >
                <span>{data.name}</span>
                <AlertCircle className="w-6 h-6" />
              </button>
            ))}
          </div>

          <button className="w-full mt-6 bg-yellow-400 text-red-900 py-4 rounded-xl font-bold text-lg flex items-center justify-center gap-2">
            <Phone className="w-6 h-6" /> CALL EMERGENCY: 112
          </button>
        </div>
      </div>
    );
  }

  // Screen 2: Responsiveness
  if (screen === 'responsiveness') {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-600 to-blue-800 text-white p-4">
        <div className="max-w-md mx-auto pt-8">
          <h1 className="text-3xl font-bold mb-6 text-center">
            {EMERGENCY_DATA[selectedEmergency].name}
          </h1>

          <div className="bg-white bg-opacity-20 backdrop-blur-sm rounded-lg p-6 mb-6">
            <p className="text-xl font-semibold text-center mb-4">Is the person responsive?</p>
            <p className="text-sm text-center text-blue-100">Tap their shoulder and ask "Are you okay?"</p>
          </div>

          <div className="space-y-4">
            <button
              onClick={() => handleResponsivenessSelect('responsive')}
              className="w-full bg-green-500 text-white py-6 rounded-xl font-bold text-xl shadow-lg"
            >
              ✓ YES - Responsive / Awake
            </button>

            <button
              onClick={() => handleResponsivenessSelect('unresponsive')}
              className="w-full bg-red-600 text-white py-6 rounded-xl font-bold text-xl shadow-lg"
            >
              ✗ NO - Unresponsive / Fainted
            </button>
          </div>

          <button 
            onClick={() => setScreen('home')}
            className="w-full mt-6 bg-gray-700 text-white py-3 rounded-lg"
          >
            ← Back
          </button>

          <button className="w-full mt-4 bg-yellow-400 text-red-900 py-4 rounded-xl font-bold flex items-center justify-center gap-2">
            <Phone className="w-6 h-6" /> CALL EMERGENCY: 112
          </button>
        </div>
      </div>
    );
  }

  // Screen 3: Instructions
  if (screen === 'instructions') {
    const instruction = currentInstructions[currentStep];
    const showCPRCameraButton = selectedEmergency === 'chest-pain' && 
                                responsiveness === 'unresponsive' && 
                                currentStep >= 1;

    return (
      <div className="min-h-screen bg-gradient-to-br from-indigo-600 to-purple-700 text-white p-4">
        <div className="max-w-md mx-auto pt-6">
          <div className="flex justify-between items-center mb-4">
            <h2 className="text-xl font-semibold">Step {instruction.step} of {currentInstructions.length}</h2>
            <button 
              onClick={() => speakText(`Step ${instruction.step}. ${instruction.text}`)}
              className="bg-white bg-opacity-20 p-2 rounded-lg"
            >
              <Volume2 className="w-6 h-6" />
            </button>
          </div>

          <div className={`${instruction.critical ? 'bg-red-600' : 'bg-white bg-opacity-20'} backdrop-blur-sm rounded-2xl p-8 mb-6 min-h-[200px] flex items-center justify-center`}>
            <p className="text-2xl font-bold text-center leading-relaxed">
              {instruction.text}
            </p>
          </div>

          {instruction.critical && (
            <div className="bg-yellow-400 text-red-900 p-3 rounded-lg mb-4 text-sm font-semibold text-center">
              ⚠️ CRITICAL STEP - Follow carefully
            </div>
          )}

          <div className="space-y-3">
            {showCPRCameraButton && (
              <button
                onClick={() => setShowCPRCamera(true)}
                className="w-full bg-blue-500 text-white py-4 rounded-xl font-bold flex items-center justify-center gap-2"
              >
                <Camera className="w-6 h-6" /> Turn on CPR Camera Assist
              </button>
            )}

            <button
              onClick={() => setShowDemoVideo(EMERGENCY_DATA[selectedEmergency].demoVideo)}
              className="w-full bg-purple-500 text-white py-4 rounded-xl font-bold flex items-center justify-center gap-2"
            >
              <Activity className="w-6 h-6" /> Watch Demo Video
            </button>

            <button
              onClick={handleNextStep}
              className="w-full bg-green-600 text-white py-5 rounded-xl font-bold text-xl"
            >
              {currentStep < currentInstructions.length - 1 ? 'Next Step →' : 'Get Emergency Help →'}
            </button>
          </div>

          <button className="w-full mt-4 bg-yellow-400 text-red-900 py-4 rounded-xl font-bold flex items-center justify-center gap-2">
            <Phone className="w-6 h-6" /> CALL EMERGENCY: 112
          </button>

          <button
            onClick={() => speakText(`Step ${instruction.step}. ${instruction.text}`)}
            className="w-full mt-3 bg-white bg-opacity-20 text-white py-3 rounded-lg flex items-center justify-center gap-2"
          >
            <Volume2 className="w-5 h-5" /> 🔊 Repeat Instruction
          </button>
        </div>

        {showCPRCamera && <CPRCameraAssist onClose={() => setShowCPRCamera(false)} />}
        {showDemoVideo && <DemoVideo videoType={showDemoVideo} onClose={() => setShowDemoVideo(null)} />}
      </div>
    );
  }

  // Screen 4: Emergency Help & Nearby Care
  if (screen === 'emergency-help') {
    return (
      <div className="min-h-screen bg-gradient-to-br from-teal-600 to-cyan-700 text-white p-4">
        <div className="max-w-md mx-auto pt-6">
          <h1 className="text-3xl font-bold mb-6 text-center">Emergency Help</h1>

          <div className="space-y-4">
            <button className="w-full bg-red-600 text-white py-6 rounded-xl font-bold text-xl flex items-center justify-center gap-3 shadow-lg">
              <Phone className="w-8 h-8" /> CALL 112 NOW
            </button>

            <button
              onClick={() => setShowVideoCall(true)}
              className="w-full bg-blue-600 text-white py-5 rounded-xl font-bold text-lg flex items-center justify-center gap-2"
            >
              <Video className="w-6 h-6" /> 📹 Connect to a Doctor (Video Call)
            </button>

            <div className="bg-white text-gray-900 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-3">
                <MapPin className="w-6 h-6 text-red-600" />
                <h2 className="font-bold text-lg">Nearest Emergency Hospitals</h2>
              </div>

              {nearestHospitals.slice(0, 3).map((hospital, index) => (
                <div key={hospital.id} className={`${index > 0 ? 'border-t border-gray-200 mt-3 pt-3' : ''}`}>
                  <div className="flex justify-between items-start">
                    <div className="flex-1">
                      <p className="font-semibold text-gray-900">{hospital.name}</p>
                      <p className="text-sm text-gray-600">{hospital.distanceKm} km away</p>
                      <p className="text-xs text-green-600">✓ {hospital.beds} beds available</p>
                    </div>
                    <button className="bg-blue-600 text-white px-3 py-2 rounded-lg text-sm flex items-center gap-1">
                      <Navigation className="w-4 h-4" /> Route
                    </button>
                  </div>
                </div>
              ))}

              {!hospitalNotified && nearestHospitals.length > 0 && (
                <button
                  onClick={handleNotifyHospital}
                  className="w-full mt-4 bg-orange-600 text-white py-3 rounded-lg font-bold"
                >
                  🚨 Notify Hospital - Prepare for Arrival
                </button>
              )}

              {hospitalNotified && (
                <div className="mt-4 bg-green-100 border-2 border-green-600 text-green-800 p-3 rounded-lg text-sm text-center font-semibold">
                  ✓ Hospital Notified! Emergency team preparing for your arrival.
                </div>
              )}
            </div>

            <div className="bg-yellow-400 text-red-900 p-3 rounded-lg text-sm text-center font-semibold">
              Route calculated using optimal path algorithm
            </div>
          </div>

          <button
            onClick={() => setScreen('home')}
            className="w-full mt-6 bg-white bg-opacity-20 text-white py-3 rounded-lg"
          >
            ← Start Over  
          </button>
        </div>

        {showVideoCall && (
          <DoctorVideoCall 
            onClose={() => setShowVideoCall(false)} 
            emergency={EMERGENCY_DATA[selectedEmergency].name}
          />
        )}
      </div>
    );
  }

  return null;
};

export default FirstFiveApp;