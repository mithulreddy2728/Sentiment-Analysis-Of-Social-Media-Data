export type SentimentLabel = "positive" | "negative" | "neutral";

export interface DistributionItem {
  label: SentimentLabel;
  value: number;
}

export interface TrendPoint {
  timestamp: string;
  positive: number;
  negative: number;
  neutral: number;
}

export interface KeywordItem {
  keyword: string;
  count: number;
}

export interface EmotionItem {
  emotion: string;
  value: number;
}

export interface GeoItem {
  region: string;
  positive_ratio: number;
  sample_size: number;
}

export interface AlertItem {
  timestamp: string;
  title: string;
  severity: "low" | "medium" | "high";
  details: string;
}

export interface KPIItem {
  positive_ratio: number;
  negative_ratio: number;
  neutral_ratio: number;
  total_posts: number;
  average_score: number;
  top_topic: string;
}

export interface DashboardResponse {
  filters: {
    topic: string | null;
    platform: string | null;
    sentiment: SentimentLabel | null;
  };
  kpis: KPIItem;
  distribution: DistributionItem[];
  trend: TrendPoint[];
  keywords: KeywordItem[];
  emotions: EmotionItem[];
  geo_breakdown: GeoItem[];
  alerts: AlertItem[];
}

export interface SocialPost {
  id: string;
  platform: "twitter" | "reddit" | "youtube";
  author: string;
  text: string;
  created_at: string;
  topic: string;
  hashtags: string[];
  geo?: string | null;
  likes: number;
  comments: number;
  shares: number;
  sentiment: SentimentLabel;
  sentiment_score: number;
  emotion: string;
  keywords: string[];
}
