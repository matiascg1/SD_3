-- Advanced WordCount with cleaning (Task 3 Requirements)

answers = LOAD '$input' USING PigStorage('\n') AS (line:chararray);

-- Tokenize and flatten
words = FOREACH answers GENERATE FLATTEN(TOKENIZE(line)) as word;

-- Convert to lower case and filter
clean_words = FOREACH words GENERATE LOWER(word) as word;

-- Load stopwords (assumes file is in the same HDFS dir or passed)
-- For simplicity in this setup, we filter common short words or punctuation manually if we don't use a join
-- A better approach is filtering by regex matches for real words (alphanumeric)

filtered_words = FILTER clean_words BY (SIZE(word) > 2) AND (word matches '[a-z]+');

-- Group and Count
grouped = GROUP filtered_words BY word;
wordcount = FOREACH grouped GENERATE group, COUNT(filtered_words) as count;

-- Order by frequency (optional but useful for Top N)
ordered_wordcount = ORDER wordcount BY count DESC;

-- Store
STORE ordered_wordcount INTO '$output';
