import django.db.models.deletion
from django.db import migrations, models


CATEGORIES = (
    ("Kegiatan Sekolah", "kegiatan-sekolah"),
    ("Pengumuman", "pengumuman"),
    ("Prestasi & Lomba", "prestasi-lomba"),
    ("Edukasi Orang Tua", "edukasi-orang-tua"),
    ("Informasi Umum", "informasi-umum"),
)


def seed_categories(apps, schema_editor):
    KategoriBerita = apps.get_model("api", "KategoriBerita")
    for urutan, (nama, slug) in enumerate(CATEGORIES, start=1):
        KategoriBerita.objects.get_or_create(
            slug=slug,
            defaults={"nama": nama, "urutan": urutan, "aktif": True},
        )


def remove_categories(apps, schema_editor):
    apps.get_model("api", "KategoriBerita").objects.filter(
        slug__in=[slug for _, slug in CATEGORIES]
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0003_agenda'),
    ]

    operations = [
        migrations.CreateModel(
            name='KategoriBerita',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nama', models.CharField(max_length=120, unique=True)),
                ('slug', models.SlugField(max_length=140, unique=True)),
                ('urutan', models.PositiveIntegerField(default=0)),
                ('aktif', models.BooleanField(default=True)),
            ],
            options={
                'verbose_name': 'Kategori Berita',
                'verbose_name_plural': 'Kategori Berita',
                'ordering': ['urutan', 'id'],
            },
        ),
        migrations.AddField(
            model_name='berita',
            name='kategori',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='berita', to='api.kategoriberita'),
        ),
        migrations.RunPython(seed_categories, remove_categories),
    ]
