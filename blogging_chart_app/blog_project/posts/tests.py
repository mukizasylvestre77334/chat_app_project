from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post

# Create your tests here.
class BlogTests(TestCase):
  @classmethod

  def setUpTestData(cls):
    user1=User.objects.create_user(username="lasta",password="umugati23")
    user1.save()
    user_body=Post.objects.create(author=user1,title="Umunezero",body="Mubintu bitubaho byose tugomba kunezerwa, kandi tukanezeza nabandi")
    user_body.save()
  def test_blog_content(self):
    post=Post.objects.get(id=1)
    author=f'{post.author}'
    title=f'{post.title}'
    body=f'{post.body}'
    self.assertEqual(author,"lasta")
    self.assertEqual(title,"Umunezero")
    self.assertEqual(body,"Mubintu bitubaho byose tugomba kunezerwa, kandi tukanezeza nabandi")