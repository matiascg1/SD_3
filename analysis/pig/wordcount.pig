-- Load data
answers = LOAD '$input' USING PigStorage('\n') AS (line:chararray);

-- Tokenize
words = FOREACH answers GENERATE FLATTEN(TOKENIZE(line)) as word;

-- Group by word
grouped = GROUP words BY word;

-- Count
wordcount = FOREACH grouped GENERATE group, COUNT(words);

-- Store results
STORE wordcount INTO '$output';
