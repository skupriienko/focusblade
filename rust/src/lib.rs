#![forbid(unsafe_code)]

/// Evaluates Miller's Law WIP gate: returns (passed, limit, overflow).
pub fn miller_wip_check(item_count: usize, focus3: bool) -> (bool, usize, usize) {
    let limit = if focus3 { 3 } else { 7 };
    let overflow = item_count.saturating_sub(limit);
    (item_count <= limit, limit, overflow)
}

/// Solves 0/1 knapsack guillotine scope amputation for integer effort and value.
pub fn guillotine_knapsack(budget: usize, items: &[(usize, u64)]) -> (u64, Vec<usize>) {
    let n = items.len();
    let mut dp = vec![vec![0u64; budget + 1]; n + 1];
    for i in 1..=n {
        let (effort, value) = items[i - 1];
        for w in 0..=budget {
            dp[i][w] = dp[i - 1][w];
            if effort <= w {
                let candidate = dp[i - 1][w - effort].saturating_add(value);
                if candidate > dp[i][w] {
                    dp[i][w] = candidate;
                }
            }
        }
    }
    let mut selected = Vec::new();
    let mut w = budget;
    for i in (1..=n).rev() {
        if dp[i][w] != dp[i - 1][w] {
            selected.push(i - 1);
            w -= items[i - 1].0;
        }
    }
    selected.reverse();
    (dp[n][budget], selected)
}

/// Computes Peak-End retrospective score: (max_peak + end_value) / 2.0.
pub fn peak_end_score(events: &[f64]) -> Option<(f64, f64, f64)> {
    if events.is_empty() {
        return None;
    }
    let peak = events.iter().copied().fold(f64::NEG_INFINITY, f64::max);
    let end = *events.last().unwrap_or(&0.0);
    let mean = events.iter().sum::<f64>() / (events.len() as f64);
    Some(((peak + end) / 2.0, peak, mean))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_miller_wip_limits() {
        assert_eq!(miller_wip_check(3, true), (true, 3, 0));
        assert_eq!(miller_wip_check(5, true), (false, 3, 2));
        assert_eq!(miller_wip_check(7, false), (true, 7, 0));
    }

    #[test]
    fn test_guillotine_knapsack_selects_optimal() {
        let items = vec![(5, 9), (6, 4), (3, 7)];
        let (val, idx) = guillotine_knapsack(8, &items);
        assert_eq!(val, 16);
        assert_eq!(idx, vec![0, 2]);
    }

    #[test]
    fn test_peak_end_score_calculation() {
        let (pe, peak, mean) = peak_end_score(&[2.0, 10.0, 4.0, 6.0]).expect("non-empty");
        assert!((pe - 8.0).abs() < 1e-9);
        assert!((peak - 10.0).abs() < 1e-9);
        assert!((mean - 5.5).abs() < 1e-9);
    }
}
