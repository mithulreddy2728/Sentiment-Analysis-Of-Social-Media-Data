import { MessageSquare, Repeat2, ThumbsUp } from "lucide-react";

import type { SocialPost } from "../types/dashboard";

interface PostTableProps {
  posts: SocialPost[];
}

export function PostTable({ posts }: PostTableProps) {
  return (
    <section className="rounded-[28px] border border-slate-200/80 bg-white/85 p-6 shadow-[0_18px_45px_rgba(15,23,42,0.08)]">
      <div className="mb-5 flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold text-ink">Recent social posts</h3>
          <p className="text-sm text-slate-500">Latest enriched posts with sentiment, keywords, and engagement.</p>
        </div>
      </div>
      <div className="space-y-4">
        {posts.map((post) => (
          <article key={post.id} className="rounded-3xl border border-slate-200 p-4">
            <div className="mb-3 flex flex-wrap items-center gap-3">
              <span className="rounded-full bg-slate-100 px-3 py-1 text-xs font-semibold uppercase tracking-[0.2em] text-slate-600">
                {post.platform}
              </span>
              <span className="text-sm font-medium text-slate-700">{post.author}</span>
              <span className="text-sm text-slate-400">{new Date(post.created_at).toLocaleString()}</span>
            </div>
            <p className="text-sm leading-6 text-slate-700">{post.text}</p>
            <div className="mt-4 flex flex-wrap items-center gap-3 text-sm">
              <span className="rounded-full bg-emerald-50 px-3 py-1 font-medium text-emerald-700">
                {post.sentiment}
              </span>
              <span className="rounded-full bg-amber-50 px-3 py-1 font-medium text-amber-700">
                {post.emotion}
              </span>
              <span className="rounded-full bg-slate-100 px-3 py-1 font-medium text-slate-600">
                {post.topic}
              </span>
              {post.keywords.map((keyword) => (
                <span key={`${post.id}-${keyword}`} className="rounded-full bg-orange-50 px-3 py-1 font-medium text-orange-700">
                  {keyword}
                </span>
              ))}
            </div>
            <div className="mt-4 flex gap-4 text-sm text-slate-500">
              <span className="inline-flex items-center gap-2"><ThumbsUp size={14} /> {post.likes}</span>
              <span className="inline-flex items-center gap-2"><MessageSquare size={14} /> {post.comments}</span>
              <span className="inline-flex items-center gap-2"><Repeat2 size={14} /> {post.shares}</span>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
