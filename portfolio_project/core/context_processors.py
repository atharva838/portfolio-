from .models import SiteProfile


def site_profile(request):
    """
    Makes `site_profile` available in every template's context (e.g. for the
    nav bar and footer social links) without every view having to pass it in.
    """
    return {"site_profile": SiteProfile.load()}
