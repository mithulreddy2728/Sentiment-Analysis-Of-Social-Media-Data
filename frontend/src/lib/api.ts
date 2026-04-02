import type { DashboardResponse, SocialPost } from "../types/dashboard";

const API_BASE = "http://127.0.0.1:8000/api";

export async function fetchDashboard(topic: string, platform: string) {
  const params = new URLSearchParams();
  if (topic) params.set("topic", topic);
  if (platform !== "all") params.set("platform", platform);
  const response = await fetch(`${API_BASE}/analytics/dashboard?${params.toString()}`);
  if (!response.ok) {
    throw new Error("Failed to load dashboard data");
  }
  return (await response.json()) as DashboardResponse;
}

export async function fetchPosts(topic: string, platform: string) {
  const params = new URLSearchParams();
  if (topic) params.set("topic", topic);
  if (platform !== "all") params.set("platform", platform);
  const response = await fetch(`${API_BASE}/posts?${params.toString()}`);
  if (!response.ok) {
    throw new Error("Failed to load posts");
  }
  return (await response.json()) as SocialPost[];
}

export function createStream(topic: string) {
  const params = new URLSearchParams();
  if (topic) params.set("topic", topic);
  return new EventSource(`${API_BASE}/analytics/stream?${params.toString()}`);
}
