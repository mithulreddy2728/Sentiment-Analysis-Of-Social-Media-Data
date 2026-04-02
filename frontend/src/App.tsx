import { Activity, Globe2, LineChart, ShieldAlert } from "lucide-react";
import { useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Line,
  LineChart as ReLineChart,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import { ChartCard } from "./components/ChartCard";
import { PostTable } from "./components/PostTable";
import { StatCard } from "./components/StatCard";
import { useDashboardData } from "./hooks/useDashboardData";

const palette = {
  positive: "#22c55e",
  negative: "#ef4444",
  neutral: "#f59e0b",
};

const topicOptions = ["#IPL", "#Elections", "Product Launch", "SaaS Incident", ""];
const platformOptions = ["all", "twitter", "reddit", "youtube"];

export default function App() {
  const [topic, setTopic] = useState("#IPL");
  const [platform, setPlatform] = useState("all");
  const { dashboard, posts, loading, error, liveMessage } = useDashboardData(topic, platform);

  return (
    <div className="min-h-screen bg-[radial-gradient(circle_at_top_left,_rgba(249,115,22,0.2),_transparent_24%),linear-gradient(180deg,_#fffaf5_0%,_#f8fafc_48%,_#eff6ff_100%)] text-ink">
      <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
        <header className="rounded-[32px] border border-white/60 bg-white/70 p-8 shadow-[0_20px_60px_rgba(15,23,42,0.08)] backdrop-blur">
          <div className="flex flex-col gap-8 lg:flex-row lg:items-end lg:justify-between">
            <div className="max-w-2xl">
              <span className="inline-flex rounded-full bg-orange-100 px-4 py-2 text-xs font-semibold uppercase tracking-[0.25em] text-orange-700">
                Social Media Sentiment Intelligence
              </span>
              <h1 className="mt-4 text-4xl font-semibold leading-tight sm:text-5xl">
                Track public mood, detect spikes, and surface what people really feel.
              </h1>
              <p className="mt-4 text-base leading-7 text-slate-600">
                Live multi-platform sentiment analysis across Twitter/X, Reddit, and YouTube with polarity, emotion signals, geo trends, and alert detection.
              </p>
            </div>

            <div className="grid gap-4 rounded-[28px] bg-slate-950 p-5 text-white sm:grid-cols-2">
              <label className="text-sm">
                <span className="mb-2 block text-slate-300">Topic / hashtag</span>
                <select
                  value={topic}
                  onChange={(event) => setTopic(event.target.value)}
                  className="w-full rounded-2xl border border-slate-700 bg-slate-900 px-4 py-3 outline-none"
                >
                  {topicOptions.map((option) => (
                    <option key={option || "all-topics"} value={option}>
                      {option || "All topics"}
                    </option>
                  ))}
                </select>
              </label>
              <label className="text-sm">
                <span className="mb-2 block text-slate-300">Platform</span>
                <select
                  value={platform}
                  onChange={(event) => setPlatform(event.target.value)}
                  className="w-full rounded-2xl border border-slate-700 bg-slate-900 px-4 py-3 outline-none"
                >
                  {platformOptions.map((option) => (
                    <option key={option} value={option}>
                      {option === "all" ? "All platforms" : option}
                    </option>
                  ))}
                </select>
              </label>
              <div className="rounded-3xl border border-emerald-400/30 bg-emerald-500/10 p-4 sm:col-span-2">
                <p className="text-xs font-semibold uppercase tracking-[0.24em] text-emerald-200">Live tracking</p>
                <p className="mt-2 text-sm leading-6 text-emerald-50">{liveMessage}</p>
              </div>
            </div>
          </div>
        </header>

        {error ? (
          <div className="mt-8 rounded-3xl border border-red-200 bg-red-50 p-5 text-red-700">{error}</div>
        ) : null}

        <section className="mt-8 grid gap-5 md:grid-cols-2 xl:grid-cols-4">
          <StatCard
            label="Positive share"
            value={`${Math.round(dashboard.kpis.positive_ratio * 100)}%`}
            hint={`Top topic: ${dashboard.kpis.top_topic}`}
            icon={<LineChart size={18} />}
          />
          <StatCard
            label="Negative share"
            value={`${Math.round(dashboard.kpis.negative_ratio * 100)}%`}
            hint={dashboard.alerts[0]?.title ?? "No major negative spike right now"}
            icon={<ShieldAlert size={18} />}
          />
          <StatCard
            label="Tracked posts"
            value={`${dashboard.kpis.total_posts}`}
            hint={loading ? "Refreshing data..." : "Across all ingested platforms"}
            icon={<Activity size={18} />}
          />
          <StatCard
            label="Geo coverage"
            value={`${dashboard.geo_breakdown.length}`}
            hint="Regions with usable location signals"
            icon={<Globe2 size={18} />}
          />
        </section>

        <section className="mt-8 grid gap-6 xl:grid-cols-3">
          <ChartCard title="Sentiment distribution" subtitle="Polarity mix across the current filter selection.">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={dashboard.distribution} dataKey="value" nameKey="label" innerRadius={70} outerRadius={105}>
                  {dashboard.distribution.map((entry) => (
                    <Cell key={entry.label} fill={palette[entry.label]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </ChartCard>

          <ChartCard title="Keyword frequency" subtitle="Terms driving the current conversation.">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={dashboard.keywords}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="keyword" tickLine={false} axisLine={false} />
                <YAxis tickLine={false} axisLine={false} />
                <Tooltip />
                <Bar dataKey="count" fill="#f97316" radius={[10, 10, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </ChartCard>

          <ChartCard title="Emotion signals" subtitle="Beyond polarity to show likely audience mood.">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={dashboard.emotions}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="emotion" tickLine={false} axisLine={false} />
                <YAxis tickLine={false} axisLine={false} />
                <Tooltip />
                <Bar dataKey="value" fill="#0f172a" radius={[10, 10, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </ChartCard>
        </section>

        <section className="mt-6 grid gap-6 xl:grid-cols-[1.8fr_1fr]">
          <ChartCard title="Trend over time" subtitle="Hourly sentiment movement for spike detection and timeline analysis.">
            <ResponsiveContainer width="100%" height="100%">
              <ReLineChart data={dashboard.trend}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis
                  dataKey="timestamp"
                  tickFormatter={(value) => new Date(value).toLocaleTimeString([], { hour: "numeric" })}
                  tickLine={false}
                  axisLine={false}
                />
                <YAxis tickLine={false} axisLine={false} />
                <Tooltip labelFormatter={(value) => new Date(value).toLocaleString()} />
                <Line type="monotone" dataKey="positive" stroke={palette.positive} strokeWidth={3} dot={false} />
                <Line type="monotone" dataKey="negative" stroke={palette.negative} strokeWidth={3} dot={false} />
                <Line type="monotone" dataKey="neutral" stroke={palette.neutral} strokeWidth={3} dot={false} />
              </ReLineChart>
            </ResponsiveContainer>
          </ChartCard>

          <section className="rounded-[28px] border border-slate-200/80 bg-white/85 p-6 shadow-[0_18px_45px_rgba(15,23,42,0.08)]">
            <h3 className="text-lg font-semibold text-ink">Alerts and geo breakdown</h3>
            <p className="text-sm text-slate-500">Watch for negative spikes and strongest regions.</p>

            <div className="mt-5 space-y-3">
              {dashboard.alerts.length ? (
                dashboard.alerts.map((alert, index) => (
                  <div key={`${alert.timestamp}-${index}`} className="rounded-3xl border border-red-100 bg-red-50 p-4">
                    <div className="text-sm font-semibold text-red-700">{alert.title}</div>
                    <div className="mt-1 text-xs text-red-500">{new Date(alert.timestamp).toLocaleString()}</div>
                    <p className="mt-2 text-sm text-red-600">{alert.details}</p>
                  </div>
                ))
              ) : (
                <div className="rounded-3xl border border-emerald-100 bg-emerald-50 p-4 text-sm text-emerald-700">
                  No critical negative spike detected in the visible time window.
                </div>
              )}
            </div>

            <div className="mt-6 space-y-3">
              {dashboard.geo_breakdown.map((item) => (
                <div key={item.region} className="rounded-3xl border border-slate-200 p-4">
                  <div className="flex items-center justify-between">
                    <span className="font-medium text-slate-700">{item.region}</span>
                    <span className="text-sm text-slate-500">{item.sample_size} posts</span>
                  </div>
                  <div className="mt-3 h-2 rounded-full bg-slate-100">
                    <div className="h-2 rounded-full bg-emerald-500" style={{ width: `${item.positive_ratio * 100}%` }} />
                  </div>
                  <p className="mt-2 text-sm text-slate-500">{Math.round(item.positive_ratio * 100)}% positive sentiment</p>
                </div>
              ))}
            </div>
          </section>
        </section>

        <div className="mt-6">
          <PostTable posts={posts} />
        </div>
      </div>
    </div>
  );
}
