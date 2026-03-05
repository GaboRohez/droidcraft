package com.example.app.base;

import android.os.Bundle;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;

/**
 * Example of a custom base Fragment class with abstract methods.
 * Use this as a test case for the Android Feature Generator.
 */
public abstract class BaseFragment extends Fragment {
    
    /**
     * Returns the title to be displayed in the toolbar
     */
    protected abstract String getTitle();
    
    /**
     * Determines if this fragment requires authentication
     */
    protected abstract boolean requiresAuth();
    
    /**
     * Returns the analytics screen name
     */
    protected abstract String getScreenName();
    
    @Override
    public void onCreate(@Nullable Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        
        // Common initialization logic
        if (requiresAuth() && !isUserAuthenticated()) {
            navigateToLogin();
        }
        
        logScreenView(getScreenName());
    }
    
    @Override
    public void onResume() {
        super.onResume();
        
        // Update toolbar title
        if (getActivity() != null) {
            getActivity().setTitle(getTitle());
        }
    }
    
    // Helper methods
    private boolean isUserAuthenticated() {
        // Placeholder implementation
        return true;
    }
    
    private void navigateToLogin() {
        // Placeholder implementation
    }
    
    private void logScreenView(String screenName) {
        // Placeholder implementation
        System.out.println("Screen view: " + screenName);
    }
}
