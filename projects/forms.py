from django.forms import ModelForm
from .models import Projects, Review
from django import forms


class ReviewForm(ModelForm):
    class Meta:
        model = Review
        fields = ['value','body']

        labels = {
            'value': 'Place your vote',
            'body': 'Add a comment with your vote',
        }



    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, fields in self.fields.items():
            fields.widget.attrs.update({'class': 'input'})



class ProjectForm(ModelForm):
    class Meta:
        model = Projects
        fields = ['title', 'featured_image', 'description', 'demo_link', 'source_link', 'tegs']

        widgets = {
            'tegs': forms.CheckboxSelectMultiple(),        }


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, fields in self.fields.items():
            fields.widget.attrs.update({'class': 'input'})



            # self.fields['title'].widget.attrs.update({'class': 'input'})



