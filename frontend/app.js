
const SUPABASE_URL = 'https://hfbvcompfkyfocauygmq.supabase.co/';
const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImhmYnZjb21wZmt5Zm9jYXV5Z21xIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTcxNTUyNTMsImV4cCI6MjA3MjczMTI1M30.uk-spUNKEfoDG4kltHxFvCLkBX_mZjEx8rvthkZFF1A';

const supabase = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

const emailInput = document.getElementById('email');
const passwordInput = document.getElementById('password');
const signupButton = document.getElementById('signup');
const loginButton = document.getElementById('login');


const handleSignUp1 = async () => {
    const email = emailInput.value;
    const password = passwordInput.value;

    const { data, error } = await supabase.auth.signUp({
        email: email,
        password: password,
    });

    if (error) {
        console.error('Error signing up:', error.message);
        statusElement.textContent = `Error: ${error.message}`;
    } else {
        console.log('Sign up successful:', data);
        statusElement.textContent = 'Sign up successful! Check your email for verification.';
        // By default, Supabase sends a confirmation email. Disable this in settings if you want immediate login.
    }
};

// --- 4. Log In Function ---
const handleLogin1 = async () => {
    const email = emailInput.value;
    const password = passwordInput.value;

    // Use Supabase auth function to sign in a user
    const { data, error } = await supabase.auth.signInWithPassword({
        email: email,
        password: password,
    });

    if (error) {
        console.error('Error logging in:', error.message);
        statusElement.textContent = `Error: ${error.message}`;
    }else {
    console.log('Login successful:', data);
    

    statusElement.textContent = `Login successful! Welcome, ${data.user.email}`; 
};

signupButton.addEventListener('click', handleSignUp1);
loginButton.addEventListener('click', handleLogin1);
}