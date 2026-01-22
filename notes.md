If i was manually moderating content, what steps would i take?
    -> Get content text
    -> Find obscene and vulgar words/meanings
    -> Block/blur the content from being displayed in any public sites or blogs.
    -> Report the user who sent the content that doesn't fit the norms

What information do i need from the user?
    -> User name
    -> User content/message (the one that has to be considered for moderation)
    
What information should i give back?
    -> If the content is flagged for moderation, i'd give a warning to the user about guidelines.
    -> If not flagged, the user is free to post contents until next flag.

What happens between receiving and responding?
    -> The system receives the message along with the user object in a pipeline (queue)
    -> the message is deconstructed to keywords and stopwords, punctuations are removed.
    -> the keywords will be checked with a known DB containing flaggable words or meanings that breach guidelines
    -> If there are significant amounts of flaggable words in the keywords, the message gets blocked and returned back to user
    -> the responds back to the user with a warning message about adhereing to community guidelines.