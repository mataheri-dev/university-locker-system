"""Owner-facing confirmation for the web client. No external delivery in Mission 02."""


def present(booking, assigned):
    result = {
        "reservationId": str(booking.id),
        "studentId": str(booking.student_id),
        "locationId": str(booking.site_id),
        "startAt": booking.start_at.isoformat(),
        "endAt": booking.end_at.isoformat(),
        "status": booking.status,
        "policyVersion": booking.version,
        "assignedLocker": {
            "lockerId": str(assigned.locker_id),
            "lockerNumber": assigned.number,
            "assignmentId": str(assigned.id),
        },
    }
    if booking.status == "CANCELLED":
        result["cancellationReason"] = "STUDENT_REQUEST"
    return result
