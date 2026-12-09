from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

def register(request):
    """Allow an end user to register a new account.
    
    Returns:
        if form.is_valid() conditions met: Redirect to home page
        If not met: The blank registration form page"""
    if request.method != 'POST':
        # Generate a blank registration form
        form = UserCreationForm()
    else:
        # Store and validate the new user data
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            # Log in with the new account and redirect to home page
            login(request, new_user)
            return redirect('learning_logs:index')

    # Generate a blank registration form page if no input or fails validation
    context = {'form': form}
    return render(request, 'registration/register.html', context)