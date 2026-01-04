from django.shortcuts import render
from django.views.generic import TemplateView


class GameIndexView(TemplateView):
    """Main game landing page"""

    template_name = "index.html"


class GameView(TemplateView):
    """Game play page"""

    template_name = "game.html"
