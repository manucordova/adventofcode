class InvalidDateError(Exception):
    """Error raised when an invalid challenge date is requested.

    Parameters
    ----------
    Exception : InvalidDateError
        An invalid date is requested.
    """


class UnexpectedResponseError(Exception):
    """Error raised when getting an unexpected HTML response.

    Parameters
    ----------
    Exception : UnexpectedResponseError
        Got an unexpected HTML response.
    """


class TokenError(Exception):
    """Error raised when the AOC session token is missing.

    Parameters
    ----------
    Exception : TokenError
        The AOC session token is missing.
    """


class WrongLevelError(Exception):
    """Error raised when an unexpected level is obtained.

    Parameters
    ----------
    Exception : WrongLevelError
        The level obtained is invalid.
    """
