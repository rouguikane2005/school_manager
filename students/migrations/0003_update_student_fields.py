from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0002_inscription'),
    ]

    operations = [
        migrations.RenameField(
            model_name='student',
            old_name='prenom',
            new_name='first_name',
        ),
        migrations.RenameField(
            model_name='student',
            old_name='nom',
            new_name='last_name',
        ),
        migrations.RenameField(
            model_name='student',
            old_name='date_naissance',
            new_name='birth_date',
        ),
        migrations.RenameField(
            model_name='student',
            old_name='createdat',
            new_name='created_at',
        ),
        migrations.RemoveField(
            model_name='student',
            name='ine',
        ),
        migrations.AlterField(
            model_name='student',
            name='email',
            field=models.EmailField(max_length=254, unique=True, verbose_name='email'),
        ),
        migrations.AddField(
            model_name='student',
            name='classe',
            field=models.CharField(default='L1', max_length=10, verbose_name='classe'),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='student',
            name='active',
            field=models.BooleanField(default=True, verbose_name='actif'),
 ),
    ]