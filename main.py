def build_token_to_id_vocab(sentences, specials=("<pad>", "<bos>", "<eos>", "<unk>")):
    # Add special tokens first
    vocab = {token: idx for idx, token in enumerate(specials)}

    # Add tokens from the sentences
    for sentence in sentences:
        for token in sentence.split():
            if token not in vocab:
                vocab[token] = len(vocab)

    return vocab