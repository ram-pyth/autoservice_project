from django.contrib import admin
from .models import Klientas, Automobilis, Uzsakymas, Paslauga, PaslaugosEilute


class PaslaugosEiluteInline(admin.TabularInline):
    model = PaslaugosEilute
    extra = 1  # tuščių eilučių skaičius naujoms paslaugoms
    readonly_fields = ("line_sum",)
    fields = ("kiekis", "paslauga", "line_sum")

class PaslaugosEiluteAdmin(admin.ModelAdmin):
    list_display = ("__str__", "line_sum")


class UzsakymasAdmin(admin.ModelAdmin):
    list_display = ("id", "automobilis", "data", "statusas", "total")
    list_filter = ("statusas", "data")
    inlines = [PaslaugosEiluteInline]

class PaslaugaAdmin(admin.ModelAdmin):
    list_display = ("pavadinimas", "kaina")

# Register your models here.
admin.site.register(Klientas)
admin.site.register(Automobilis)
admin.site.register(Uzsakymas, UzsakymasAdmin)
admin.site.register(Paslauga, PaslaugaAdmin)
admin.site.register(PaslaugosEilute, PaslaugosEiluteAdmin)
