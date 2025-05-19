from cruncher import NumberCruncher, NumberRequester
from unittest.mock import Mock

# get_mock = Mock()

def test_number_cruncher_likes_even_numbers():
    """Test that the crunch method saves number facts for even numbers.
    
    Given:
         A Number cruncher instance getting an even result for its "crunch" method (eg 42)

    Result:
        Method returns "Yum! 42"
        The tummy attribute contains a dict such as {'number': 42, "fact": "42 is the meaning of life."}
    
    """
    get_mock = NumberRequester()
    print(dir(NumberRequester))
    NumberRequester.call.return_value = {'number': 42, "fact": "42 is the meaning of life."}
    nc = NumberCruncher(42, NumberRequester)
    assert nc.crunch() == "Yum! 42"
    assert nc.tummy()[0] == {'number': 42, "fact": "42 is the meaning of life."}


def test_number_cruncher_hates_odd_numbers():
    """Test that the crunch method rejects number facts for odd numbers.
    
    Given:
         A Number cruncher instance getting an odd result for its "crunch" method eg 13

    Result:
        Method returns "Yuk! 13"
        The tummy attribute is unchanged.
    
    """
    get_mock = Mock()
    get_mock.call.return_value = {'number': 41, "fact": "41 is not the meaning of life."}
    nc = NumberCruncher(41, get_mock)
    assert nc.crunch() == "Yuk! 41"
    # print(nc.tummy())
    # assert nc.tummy()[0] == {'number': 41, "fact": "41 is not the meaning of life."}


def test_number_cruncher_discards_oldest_item_when_tummy_full():
    """Test that the crunch method maintains a maximum number of facts.
    
    Given:
         A Number cruncher instance with tummy size 3 having 3 items in tummy getting 
         an even result for its "crunch" method, eg 24.

    Result:
        Method deletes oldest result from tummy (eg 42)
        Method returns "Burp! 42"
        The tummy attribute contains 24 but not 42.
    
    """
    get_mock = Mock()
    nc = NumberCruncher(3, get_mock)

    get_mock.call.return_value = {'number': 46, "fact": "46 is not the meaning of life."}
    nc.crunch()
    get_mock.call.return_value = {'number': 40, "fact": "40 is not the meaning of life."}
    nc.crunch()
    get_mock.call.return_value = {'number': 38, "fact": "38 is not the meaning of life."}
    nc.crunch()
    get_mock.call.return_value = {'number': 42, "fact": "42 is not the meaning of life."}

    assert nc.crunch() == "Burp! 46"
    # print(nc.tummy())
   

def test_number_cruncher_raises_runtime_error_if_invalid_number_request():
    """Test that there is a runtime error if NumberRequester response is
        invalid

        Given:
            A NumberCruncher instance, receiving an invalid NumberRequester
            response (eg an AttributeError)

        Result: 
            Raises RuntimeError
    """
    pass