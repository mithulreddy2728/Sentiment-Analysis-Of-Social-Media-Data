import { useEffect, useState } from "react";

import { createStream, fetchDashboard, fetchPosts } from "../lib/api";
import type { DashboardResponse, SocialPost } from "../types/dashboard";

const emptyDashboard: DashboardResponse = {
  filters: { topic: null, platform: null, sentiment: null },
  kpis: {
    positive_ratio: 0,
    negative_ratio: 0,
    neutral_ratio: 0,
    total_posts: 0,
    average_score: 0,
    top_topic: "N/A",
  },
  distribution: [],
  trend: [],
  keywords: [],
  emotions: [],
  geo_breakdown: [],
  alerts: [],
};

export function useDashboardData(topic: string, platform: string) {
  const [dashboard, setDashboard] = useState<DashboardResponse>(emptyDashboard);
  const [posts, setPosts] = useState<SocialPost[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [liveMessage, setLiveMessage] = useState("Waiting for live sentiment updates...");

  useEffect(() => {
    let cancelled = false;

    async function load() {
      try {
        setLoading(true);
        const [dashboardData, postData] = await Promise.all([
          fetchDashboard(topic, platform),
          fetchPosts(topic, platform),
        ]);
        if (!cancelled) {
          setDashboard(dashboardData);
          setPosts(postData);
          setError(null);
        }
      } catch (loadError) {
        if (!cancelled) {
          setError(loadError instanceof Error ? loadError.message : "Unknown error");
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    }

    load();
    return () => {
      cancelled = true;
    };
  }, [topic, platform]);

  useEffect(() => {
    const stream = createStream(topic);
    stream.onmessage = (event) => {
      const data = JSON.parse(event.data) as { message: string; payload: { top_keyword?: string | null } };
      const keyword = data.payload.top_keyword ? ` Top keyword: ${data.payload.top_keyword}.` : "";
      setLiveMessage(`${data.message}.${keyword}`);
    };
    stream.onerror = () => {
      setLiveMessage("Live stream disconnected. Refresh after backend restart.");
      stream.close();
    };
    return () => {
      stream.close();
    };
  }, [topic]);

  return { dashboard, posts, loading, error, liveMessage };
}
