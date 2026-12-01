# Mobile Gaming Activity: Data Audit & Product Analytics

## Project Overview
This project analyzes 10 months of raw user activity logs (March – December 2022) across three mobile titles (`game 1`, `game 2`, and `game 3`). The goal was to clean tracking anomalies, evaluate player engagement across game modes and segments, and provide actionable recommendations to improve user retention.

**Dataset Summary:**
* **Raw Records:** 44,012 rows (43,896 after deduplication)
* **Unique Players:** 216
* **Timeframe:** March 1, 2022 – December 31, 2022
* **Key Attributes:** `user_id`, `activity_date`, `game_activity_name`, `total_seconds`, `language`, `has_older_device_model`, `age`

---

## Data Cleaning & Methodology
Before calculating product metrics, the raw dataset underwent an audit using Python (`pandas`):
1. **Deduplication:** Removed **116 exact duplicate rows** to prevent inflated session counts.
2. **Feature Engineering:** Parsed `game_activity_name` into two separate dimensions—`game` and `activity_type`—enabling cross-title and cross-mode comparisons.
3. **Outlier & Tracking Bug Detection:** Identified **179 records** (across 43 users) where daily playtime exceeded 24 hours (`total_seconds > 86,400`, up to 66.7 hours). This indicates a session-logging bug (multi-day sessions merged when the app stays minimized) or AFK farming. To prevent extreme outliers from skewing the results, **median** values were used as the primary engagement benchmark.

---

## Key Product Insights

### 1. Revenue & Engagement Concentration
* **`game 3` is the core flagship:** It accounts for **78.2% of the player base** (169 of 216 users) and **96.9% of total playtime** (64,813 hours).
* Median session duration in `game 3` is **13.7 minutes**, which is **6–7x higher** than in `game 1` (2.2 min) and `game 2` (1.8 min).

### 2. Primary Retention Driver: Battle Pass
* **Battle pass challenges** generate nearly half of all logged hours (**29,730 hours**) and achieve the highest median session duration at **51.2 minutes**.
* In contrast, `Main campaign` attracts high user reach (164 players) but has a much shorter median session length (**4.1 minutes**).

### 3. Hardware Bottleneck for Loyal Users
* Players using older device models (`has_older_device_model = True`, 12% of the user base) show strong habit formation, logging a median of **92 active days** (compared to **68.5 days** for newer devices).
* However, their median total playtime is **2.3x lower** (**36.7 hours** vs. **86.3 hours**), suggesting that device performance, battery drain, or overheating limits session length.

### 4. Audience Demographics & Language Segments
* Player age ranges from **14 to 83 years**, with a core demographic between **19 and 34 years** (median age: **25**).
* While Ukrainian (`uk`) represents the largest user share (**73.6%**), the most deeply engaged power users are concentrated in the `ru` (median **184.4 hours**) and `en` (median **615.6 hours**) segments.

---

## Business Recommendations
1. **Fix Session Tracking Logic:** Implement server-side session splits at midnight or inactivity timeouts to eliminate >24-hour session artifacts and ensure accurate engagement reporting.
2. **Replicate Battle Pass Mechanics:** Introduce recurring challenge loops into `game 1` and `game 2` to bridge the gap between short campaign runs and long-term retention.
3. **Introduce a "Lite" Graphics Mode:** Optimize client performance for older smartphones to capture longer sessions from an already loyal, high-frequency user segment.

---

## Tools Used
* **Python 3** (`pandas`) — data cleaning, regex parsing, outlier detection, and aggregation.
