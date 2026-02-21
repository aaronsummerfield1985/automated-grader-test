from anagram import generate_unique_anagrams, valid_dictionary_anagrams


def test_generate_unique_anagrams_with_duplicates():
    results = generate_unique_anagrams("AABCDEF")
    assert len(results) == 2520


def test_valid_dictionary_anagrams_filters_correctly():
    dictionary = {"ALTERED", "RELATED", "ALERTED", "NOTHERE"}
    results = valid_dictionary_anagrams("RELATED", dictionary)
    assert results == ["ALERTED", "ALTERED", "RELATED"]
