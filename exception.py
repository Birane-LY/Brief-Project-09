class ReservationError(Exception):
    """Exception levée pour les erreurs liées à la logique de réservation."""
    pass

class DatePasseeError(ReservationError):
    pass

class DelaiTropCourtError(ReservationError):
    pass

class DateInvalideError(ReservationError):
    pass