'use client';

import React, { useState } from 'react';
import { Play, Sparkles, Mail, User, Shield, Info, CheckCircle2, AlertTriangle, Loader2 } from 'lucide-react';

export default function Home() {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState<{ type: 'success' | 'error' | null; message: string }>({
    type: null,
    message: '',
  });

  const handleTrigger = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email) return;

    setLoading(true);
    setStatus({ type: null, message: '' });

    try {
      const response = await fetch('/api/trigger', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ name, email }),
      });

      const data = await response.json();

      if (response.ok) {
        setStatus({
          type: 'success',
          message: data.message || 'Pipeline successfully triggered on GitHub Actions!',
        });
        setName('');
        setEmail('');
      } else {
        setStatus({
          type: 'error',
          message: data.error || 'Something went wrong while triggering the pipeline.',
        });
      }
    } catch (err: any) {
      setStatus({
        type: 'error',
        message: err.message || 'Network error occurred.',
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="relative min-h-screen flex flex-col items-center justify-center p-6 overflow-hidden">
      {/* Background Gradients */}
      <div className="absolute top-[-20%] left-[-10%] w-[500px] h-[500px] rounded-full bg-emerald-500/10 blur-[120px] pointer-events-none" />
      <div className="absolute bottom-[-10%] right-[-10%] w-[600px] h-[600px] rounded-full bg-teal-500/10 blur-[130px] pointer-events-none" />

      {/* Main Container */}
      <div className="w-full max-w-4xl grid md:grid-cols-12 gap-8 items-center z-10">
        
        {/* Branding & Explanation Column (7 cols on desktop) */}
        <div className="md:col-span-7 space-y-6 text-left">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full border border-emerald-500/20 bg-emerald-500/5 text-emerald-400 text-xs font-semibold uppercase tracking-wider backdrop-blur-md">
            <Sparkles className="w-3.5 h-3.5" />
            Cloud Pipeline Active
          </div>

          <h1 className="text-4xl md:text-5xl font-black tracking-tight leading-tight">
            GROWW Review <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 to-teal-400">
              Insight Analyzer
            </span>
          </h1>

          <p className="text-gray-400 text-base md:text-lg leading-relaxed max-w-md">
            Automate data extraction, thematic mapping, and recommendations for GROWW Play Store reviews. Distribute reports securely with zero effort.
          </p>

          {/* Workflow Steps Details */}
          <div className="space-y-4 pt-4 border-t border-white/5">
            <div className="flex gap-3">
              <div className="flex-shrink-0 w-6 h-6 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 flex items-center justify-center text-xs font-bold">1</div>
              <div>
                <h4 className="text-sm font-semibold text-gray-200">Scrape & Clean</h4>
                <p className="text-xs text-gray-400">Fetch 1000 reviews & remove names/emails (PII Scrubbing)</p>
              </div>
            </div>
            <div className="flex gap-3">
              <div className="flex-shrink-0 w-6 h-6 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 flex items-center justify-center text-xs font-bold">2</div>
              <div>
                <h4 className="text-sm font-semibold text-gray-200">AI Thematic Engine</h4>
                <p className="text-xs text-gray-400">Discover and categorize themes dynamically using Groq LLM</p>
              </div>
            </div>
            <div className="flex gap-3">
              <div className="flex-shrink-0 w-6 h-6 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 flex items-center justify-center text-xs font-bold">3</div>
              <div>
                <h4 className="text-sm font-semibold text-gray-200">Email Delivery</h4>
                <p className="text-xs text-gray-400">Send custom, interactive HTML Weekly Pulse report</p>
              </div>
            </div>
          </div>
        </div>

        {/* Glassmorphic Interaction Card (5 cols on desktop) */}
        <div className="md:col-span-5 w-full">
          <div className="relative rounded-3xl border border-white/10 bg-white/[0.03] backdrop-blur-xl p-8 shadow-2xl space-y-6">
            
            {/* Glossy overlay effect */}
            <div className="absolute inset-0 rounded-3xl bg-gradient-to-tr from-white/[0.01] to-white/[0.05] pointer-events-none" />

            <div className="text-left space-y-1">
              <h2 className="text-xl font-bold text-white">Trigger Pipeline</h2>
              <p className="text-xs text-gray-400">Trigger cloud pipeline execution on-demand</p>
            </div>

            <form onSubmit={handleTrigger} className="space-y-4 text-left">
              
              {/* Recipient Name */}
              <div className="space-y-1">
                <label className="text-xs font-medium text-gray-400 flex items-center gap-1.5">
                  <User className="w-3.5 h-3.5" />
                  Recipient Name
                </label>
                <div className="relative">
                  <input
                    type="text"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    placeholder="Suvadeep"
                    className="w-full pl-4 pr-4 py-3 rounded-xl border border-white/10 bg-white/5 text-sm text-white placeholder-gray-500 focus:outline-none focus:ring-1 focus:ring-emerald-500/50 focus:border-emerald-500/50 transition-all duration-300"
                  />
                </div>
              </div>

              {/* Recipient Email */}
              <div className="space-y-1">
                <label className="text-xs font-medium text-gray-400 flex items-center gap-1.5">
                  <Mail className="w-3.5 h-3.5" />
                  Recipient Email *
                </label>
                <div className="relative">
                  <input
                    type="email"
                    required
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    placeholder="suvadeepd8@gmail.com"
                    className="w-full pl-4 pr-4 py-3 rounded-xl border border-white/10 bg-white/5 text-sm text-white placeholder-gray-500 focus:outline-none focus:ring-1 focus:ring-emerald-500/50 focus:border-emerald-500/50 transition-all duration-300"
                  />
                </div>
              </div>

              {/* Status Alert Banner */}
              {status.type && (
                <div className={`p-4 rounded-xl text-xs flex gap-2.5 items-start ${
                  status.type === 'success' 
                    ? 'bg-emerald-500/10 border border-emerald-500/20 text-emerald-300' 
                    : 'bg-red-500/10 border border-red-500/20 text-red-300'
                }`}>
                  {status.type === 'success' ? (
                    <CheckCircle2 className="w-4 h-4 flex-shrink-0 text-emerald-400 mt-0.5" />
                  ) : (
                    <AlertTriangle className="w-4 h-4 flex-shrink-0 text-red-400 mt-0.5" />
                  )}
                  <span className="leading-relaxed">{status.message}</span>
                </div>
              )}

              {/* Trigger Button */}
              <button
                type="submit"
                disabled={loading || !email}
                className="w-full relative group overflow-hidden mt-2 py-3.5 rounded-xl bg-gradient-to-r from-emerald-500 to-teal-500 font-semibold text-white text-sm shadow-lg shadow-emerald-500/20 hover:shadow-emerald-500/35 transition-all duration-300 active:scale-[0.98] disabled:opacity-50 disabled:pointer-events-none"
              >
                <div className="absolute inset-0 bg-white/10 opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
                <div className="flex items-center justify-center gap-2">
                  {loading ? (
                    <>
                      <Loader2 className="w-4 h-4 animate-spin" />
                      Triggering Cloud Pipeline...
                    </>
                  ) : (
                    <>
                      <Play className="w-4 h-4 fill-white" />
                      Trigger Analysis
                    </>
                  )}
                </div>
              </button>
            </form>

            {/* Note on execution duration */}
            <div className="flex items-start gap-2 text-[10px] text-gray-500 pt-2 border-t border-white/5 leading-relaxed text-left">
              <Info className="w-3.5 h-3.5 flex-shrink-0 mt-0.5" />
              <span>
                Asynchronous triggering will trigger GitHub Actions in the cloud. Heavy LLM parsing executes safely within GitHub limits. You will receive an email in 1-2 minutes.
              </span>
            </div>
            
          </div>
        </div>

      </div>

      {/* Security notice footer */}
      <footer className="mt-16 text-center text-xs text-gray-600 flex items-center gap-1.5 z-10">
        <Shield className="w-3.5 h-3.5 text-gray-600" />
        Zero local state on web UI. Secure API validation. Fully compliant PII controls.
      </footer>
    </main>
  );
}
