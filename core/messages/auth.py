from i18n.translator import _

class Messages:
    registered_successfully = _("Your account has been created successfully.")
    logged_in_successfully = _("You have logged in successfully.")
    logged_out_successfully = _("You have been logged out successfully.")

    user_already_exists = _("An account with this email already exists.")
    email_missing = _("Email address is required.")
    password_missing = _("Password is required.")
    user_not_found = _("No user found with the provided details.")
    invalid_credentials =  _("Invalid email or password.")

    new_passwords_not_match = _("The new passwords do not match.")
    old_password_incorrect = _("The current password you entered is incorrect.")
    password_updated_successfully = _("Your password has been updated successfully.")

    password_reset_email_sent = _(
        "If an account exists with this email, a password reset link has been sent."
    )
    passwords_not_match = _("The provided passwords do not match.")
    password_reset_completed = _("Your password has been reset successfully.")

    token_expired = _("Your session has expired. Please log in again.")
    token_invalid = _("Invalid authentication token.")
    token_invalid_expired = _("The token is invalid or has expired.")
    reset_link_invalid = _("The password reset link is invalid or has expired.")

    password_must_contain_uppercase = _(
        "Password must contain at least one uppercase letter."
    )
    password_must_contain_lowercase = _(
        "Password must contain at least one lowercase letter."
    )
    password_must_contain_digit = _("Password must contain at least one digit.")
    password_must_contain_special_char = _(
        "Password must contain at least one special character."
    )

    refresh_token_not_found = _("Refresh token not found.")
    token_refreshed_successfully = _("Your session has been refreshed successfully.")

    reset_link_sent = _("We’ve sent you a link to reset your password.")
    reset_email_body = _(
        "Click the link below to reset your password. "
        "If you did not request this, you can safely ignore this email."
    )
    reset_email_subject = _("Reset your password")

    server_error_during_token_refresh = _(
        "An unexpected error occurred while refreshing the session."
    )
