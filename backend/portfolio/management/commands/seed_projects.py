from django.core.management.base import BaseCommand
from portfolio.models import Project
SEED=[
{'title':'GRAVE — Cold Drinks','slug':'grave-cold-drinks','category':'Brand Experience / Frontend','description':'A bold beverage experience with an immersive visual identity and responsive storytelling.','live_url':'https://grave-cold-drinks-website.vercel.app/','technologies':['React','Tailwind CSS'],'display_order':1},
{'title':'Aurelia University','slug':'aurelia-university','category':'Education / ERP UI','description':'A university platform concept with admissions, academic information and institutional sections.','live_url':'https://aurelia-university-frontend.vercel.app/','technologies':['React','Tailwind CSS'],'display_order':2},
{'title':'FITCORE','slug':'fitcore','category':'Fitness / Web Platform','description':'A high-energy fitness club website with class discovery and responsive design.','live_url':'https://fitcore-react-website.vercel.app/','technologies':['React','Tailwind CSS'],'display_order':3},
{'title':'Kaustubh Kids','slug':'kaustubh-kids','category':'Education / Preschool','description':'A warm preschool website for parents to explore programs, activities and admissions.','live_url':'https://kaustubh-kids-frontend.vercel.app/','technologies':['React','Tailwind CSS'],'display_order':4},
]
class Command(BaseCommand):
    help='Create starter project entries. Add/edit image covers in Django Admin.'
    def handle(self,*args,**options):
        for item in SEED:
            Project.objects.update_or_create(slug=item['slug'],defaults=item)
        self.stdout.write(self.style.SUCCESS(f'Seeded/updated {len(SEED)} portfolio projects.'))
