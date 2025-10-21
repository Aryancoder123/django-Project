from django.shortcuts import render, redirect, get_object_or_404
from .models import Tweet
from .forms import TweetForm, UserRegisterationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.core.paginator import Paginator
from django.core.mail import send_mail, EmailMultiAlternatives


# Create your views here.
def index(request):
    return render(request, "index.html")


def tweet_list(request):
    # send_mail(
    #     "testing Mail",
    #     "This is a test mail from django application.",
    #     "aryandhawan306@gmail.com",
    #     ["aryan21023@iiitd.ac.in"],
    #     fail_silently=False,
    # )
    subject = "Welcome to Tweet App"
    from_email = "aryandhawan306@gmail.com"
    msg = "Thank you for registering in our <b> Tweet App </b> . We are excited to have you on board!"
    to_email = ["madhudhawan2307@gmail.com"]
    msg = EmailMultiAlternatives(subject, msg, from_email, to_email)
    msg.content_subtype = "html"
    msg.send()

    tweets = Tweet.objects.all().order_by("-created_at")
    p = Paginator(tweets, 4)
    page_number = request.GET.get("page")
    tweet_final = p.get_page(page_number)

    if request.method == "GET":
        st = request.GET.get("tweetname")
        if st != None:
            tweet_final = Tweet.objects.filter(text__icontains=st)
    return render(request, "tweet_list.html", {"tweets": tweet_final})


@login_required
def tweet_create(request):
    if request.method == "POST":
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect("tweet_list")
    else:
        form = TweetForm()

    return render(request, "tweet_form.html", {"form": form})


@login_required
def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user=request.user)
    if request.method == "POST":
        form = TweetForm(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect("tweet_list")
    else:
        form = TweetForm(instance=tweet)

    return render(request, "tweet_form.html", {"form": form})


@login_required
def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user=request.user)
    if request.method == "POST":
        tweet.delete()
        return redirect("tweet_list")
    return render(request, "tweet_confirm_delete.html", {"tweet": tweet})


def register(request):
    if request.method == "POST":
        form = UserRegisterationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password1"])
            user.save()
            login(request, user)
            return redirect("tweet_list")
    else:
        form = UserRegisterationForm()

    return render(request, "registration/register.html", {"form": form})
