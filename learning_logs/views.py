from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404

from .models import Topic, Entry
from .forms import TopicForm, EntryForm

def index(request):
    """Requests the home page for the Learning Log app
    
    Returns: A render of the home page index.html"""
    return render(request, 'learning_logs/index.html')

@login_required
def topics(request):
    """Displays a list of the user's topics, sorted by oldest first.
    
    Returns: A render of the user's topics page"""
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)

@login_required
def topic(request, topic_id):
    """Generates a page of entries for a topic, sorted by newest first
    
    Returns: A render of the individual topic page"""
    topic = Topic.objects.get(id=topic_id)

    check_topic_owner(request, topic)
    
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)

@login_required
def new_topic(request):
    """Allows end users to create a new topic.
    
    Returns: 
        if form.is_valid() conditions met: A redirect to the topics page
        If not met: A render of the new topic submission page."""
    
    if request.method != 'POST':
        # No input request found, generate blank form
        form = TopicForm()
    else:
        # Store and validate the input data
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            return redirect('learning_logs:topics')

    # Generate a topic submission page if no input or fails validation
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required
def new_entry(request, topic_id):
    """Allows end users to add a new entry to an existing topic.
    
    Returns: 
        if form.is_valid() conditions met: Redirect to given topic page
        If not met: A render of the new entry submission page."""
    topic = Topic.objects.get(id=topic_id)

    check_topic_owner(request, topic)

    if request.method != 'POST':
        # No input request found, generate blank form
        form = EntryForm()
    else:
        # Store and validate the input data
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)

    # Generate an entry submission page if no input or fails validation
    context = {'topic':  topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    """Allows end users to edit an existing entry.
    
    Returns:
        if form.is_valid() conditions met: Redirect to given topic page
        If not met: A render of the entry edit page"""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic
    
    check_topic_owner(request, topic)

    if request.method != 'POST':
        # No input request found, fill with existing entry data to edit
        form = EntryForm(instance=entry)
    else:
        # Store and validate the input data
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)
    
    context = {'entry': entry, 'topic': topic, 'form': form}
    return render (request, 'learning_logs/edit_entry.html', context)

def check_topic_owner(request, topic):
    """Block access to users who do not own the associated topic"""
    if topic.owner != request.user:
        raise Http404