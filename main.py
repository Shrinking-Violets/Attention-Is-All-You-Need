def build_token_to_id_vocab(sentences, specials=("<pad>", "<bos>", "<eos>", "<unk>")):
    vocab = {token: idx for idx, token in enumerate(specials)}

    for sentence in sentences:
        for token in sentence.split():
            if token not in vocab:
                vocab[token] = len(vocab)

    return vocab
def build_id_to_token_vocab(token_to_id):
    return {idx: token for token, idx in token_to_id.items()}   

def encode_sentence_to_ids(sentence, token_to_id, unk_token='<unk>'):

    unk_id = token_to_id[unk_token]
    return [token_to_id.get(token, unk_id) for token in sentence.split()]
def decode_ids_to_tokens(ids, id_to_token):
    return [id_to_token[id] for id in ids]