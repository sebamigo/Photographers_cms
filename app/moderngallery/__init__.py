import photographers.settings as settings

from django.utils.translation import gettext_lazy as _

def setupBlogpost_A_placeholders():
    settings.CMS_PLACEHOLDER_CONF['blogpost_title'] = {
        'name': _("Blog Post Titel"),
        'plugins': ['TextPlugin', 'GridContainerPlugin'],
    }

    settings.CMS_PLACEHOLDER_CONF['blogpost_image_long_part_1'] = {
        'name': _("Part 1: Breites Bild"),
        'plugins': ['FullWidthImage'],
    }
    settings.CMS_PLACEHOLDER_CONF['blogpost_content_part_1'] = {
        'name': _("Part 1: Text"),
        'plugins': ['TextPlugin', 'BlogPost_A_SingleImageRow', 'BlogPost_A_TwoImageRow', 'GridContainerPlugin'],
    }

    settings.CMS_PLACEHOLDER_CONF['blogpost_image_long_part_2'] = {
        'name': _("Part 2: Breites Bild"),
        'plugins': ['FullWidthImage'],
    }
    settings.CMS_PLACEHOLDER_CONF['blogpost_content_part_2'] = {
        'name': _("Part 2: Text"),
        'plugins': ['TextPlugin', 'BlogPost_A_SingleImageRow', 'BlogPost_A_TwoImageRow', 'GridContainerPlugin'],
    }

def setupFeaturePage_placeholders():
    settings.CMS_PLACEHOLDER_CONF['content_above'] = {
        'name': _("Inhalt Oberhalb"),
    }
    settings.CMS_PLACEHOLDER_CONF['feature_left'] = {
        'name': _("Inhalt Links"),
    }
    settings.CMS_PLACEHOLDER_CONF['feature_right'] = {
        'name': _("Inhalt Rechts"),
    }

setupBlogpost_A_placeholders()
setupFeaturePage_placeholders()