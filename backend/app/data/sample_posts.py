from datetime import datetime, timedelta, timezone

from app.models.social_post import SocialPost


def generate_sample_posts() -> list[SocialPost]:
    base = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    records = [
        ("twitter", "arya_dev", "#IPL streaming is smooth today, absolutely loving the match quality", "#IPL", ["#IPL"], "India", 314, 28, 44),
        ("twitter", "cricketpulse", "#IPL scoreboard lag is ruining the final overs for me", "#IPL", ["#IPL"], "India", 201, 17, 12),
        ("reddit", "u/cloudwatcher", "The new app update fixed the crash issue and now the feed feels fast", "Product Launch", ["#release"], "US", 89, 34, 4),
        ("youtube", "matchfan88", "Commentary is fire but the ads are too frequent and annoying", "#IPL", ["#IPL"], "UAE", 145, 58, 8),
        ("reddit", "u/policytalk", "Election coverage is balanced today and the analysis is surprisingly calm", "#Elections", ["#Elections"], "India", 54, 20, 2),
        ("twitter", "techreviewnow", "Battery drain after the patch is terrible, phone gets hot in minutes", "Gadget Launch", ["#battery"], "UK", 133, 19, 27),
        ("youtube", "dailyfinance", "Explained the budget changes clearly, very helpful breakdown", "#Budget", ["#Budget"], "India", 92, 11, 10),
        ("twitter", "opscenter", "Servers are down again, customers cannot login and support is silent", "SaaS Incident", ["#outage"], "US", 411, 73, 98),
        ("reddit", "u/gamerecap", "Patch feels neutral overall, some fixes landed but frame drops remain", "Game Patch", ["#patchday"], "Canada", 61, 12, 5),
        ("youtube", "foodvibes", "This restaurant review feels fake and overly polished", "Food Review", ["#review"], "India", 46, 8, 1),
        ("twitter", "stadiumview", "Crowd energy is unreal tonight, this is peak cricket joy", "#IPL", ["#IPL"], "India", 512, 66, 122),
        ("reddit", "u/slowapp", "Still seeing slow page loads after the rollout, pretty frustrating", "Product Launch", ["#release"], "Germany", 74, 18, 7),
    ]

    posts: list[SocialPost] = []
    for index, record in enumerate(records):
        platform, author, text, topic, hashtags, geo, likes, comments, shares = record
        created_at = base - timedelta(hours=(len(records) - index))
        posts.append(
            SocialPost(
                id=f"{platform}-{index + 1}",
                platform=platform,
                author=author,
                text=text,
                created_at=created_at,
                topic=topic,
                hashtags=hashtags,
                geo=geo,
                likes=likes,
                comments=comments,
                shares=shares,
            )
        )
    return posts
