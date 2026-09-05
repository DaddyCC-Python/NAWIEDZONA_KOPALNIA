from django.db import migrations, models
import django.db.models.deletion


def przenies_umiejetnosci(apps, schema_editor):

    Postac = apps.get_model("gra", "Postac")
    PostacUmiejetnosc = apps.get_model("gra", "PostacUmiejetnosc")

    for postac in Postac.objects.all():

        for umiejetnosc in postac.umiejetnosci.all():

            PostacUmiejetnosc.objects.create(
                postac=postac,
                umiejetnosc=umiejetnosc,
                poziom=1
            )


class Migration(migrations.Migration):

    dependencies = [
        ("gra", "0006_alter_postac_umiejetnosci"),
    ]

    operations = [

        migrations.CreateModel(
            name="PostacUmiejetnosc",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "poziom",
                    models.IntegerField(default=1),
                ),
                (
                    "postac",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        to="gra.postac",
                    ),
                ),
                (
                    "umiejetnosc",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        to="gra.umiejetnosc",
                    ),
                ),
            ],
        ),

        migrations.RunPython(przenies_umiejetnosci),

        migrations.RemoveField(
            model_name="postac",
            name="umiejetnosci",
        ),

        migrations.AddField(
            model_name="postac",
            name="umiejetnosci",
            field=models.ManyToManyField(
                blank=True,
                related_name="postacie",
                through="gra.PostacUmiejetnosc",
                to="gra.umiejetnosc",
            ),
        ),
    ]