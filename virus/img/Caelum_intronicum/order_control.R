# From this folder, run Rscript --vanilla order_control.R
library(Biostrings)
query <- as.character(readDNAStringSet("data/sequence_representative.fa")[[1]])
intron <- readDNAStringSet("data/host_NISCH_intron.fa")[[1]]
bases <- strsplit(query, "")[[1]]
k_values <- c(8, 12, 21)

windows <- function(sequence, k) {
  starts <- seq_len(nchar(sequence) - k + 1)
  substring(sequence, starts, starts + k - 1)
}

# For each k, list the words on either strand of the cattle intron.
reference_words <- list()
for (i in seq_along(k_values)) {
  k <- k_values[i]
  forward <- windows(as.character(intron), k)
  reverse <- windows(as.character(reverseComplement(intron)), k)
  reference_words[[i]] <- unique(c(forward, reverse))
}

# Count each query starting position once, even if its word matches twice.
count_matches <- function(sequence) {
  counts <- integer(length(k_values))
  for (i in seq_along(k_values)) {
    words <- windows(sequence, k_values[i])
    counts[i] <- sum(words %in% reference_words[[i]])
  }
  counts
}

observed <- count_matches(query)
possible <- nchar(query) - k_values + 1
stopifnot(all(count_matches(as.character(intron)) == length(intron) - k_values + 1))

# Each row uses one shuffled sequence for all three word lengths.
set.seed(3478)
n_shuffles <- 1000
scores <- matrix(0L, nrow = n_shuffles, ncol = length(k_values))
colnames(scores) <- paste0("k", k_values)
for (i in seq_len(n_shuffles)) {
  shuffled <- paste(sample(bases, replace = FALSE), collapse = "")
  scores[i, ] <- count_matches(shuffled)
}

as_many_matches <- integer(length(k_values))
for (i in seq_along(k_values)) {
  as_many_matches[i] <- sum(scores[, i] >= observed[i])
}
results <- data.frame(
  k = k_values, query_positions = possible, observed_matches = observed,
  observed_percent = round(100 * observed / possible, 1),
  shuffle_min = apply(scores, 2, min), shuffle_median = apply(scores, 2, median),
  shuffle_max = apply(scores, 2, max), shuffles_at_least_observed = as_many_matches,
  n_shuffles = n_shuffles, row.names = NULL
)
write.csv(data.frame(replicate = seq_len(n_shuffles), scores),
          "data/order_shuffle_scores.csv", row.names = FALSE)
write.csv(results, "data/order_control_summary.csv", row.names = FALSE)
print(results, row.names = FALSE)
