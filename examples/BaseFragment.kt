package com.example.app.base

import android.os.Bundle
import androidx.fragment.app.Fragment

/**
 * Example of a custom base Fragment class with abstract methods (Kotlin).
 * Use this as a test case for the Android Feature Generator.
 */
abstract class BaseFragment : Fragment() {
    
    /**
     * Returns the title to be displayed in the toolbar
     */
    protected abstract fun getTitle(): String
    
    /**
     * Determines if this fragment requires authentication
     */
    protected abstract fun requiresAuth(): Boolean
    
    /**
     * Returns the analytics screen name
     */
    protected abstract fun getScreenName(): String
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        // Common initialization logic
        if (requiresAuth() && !isUserAuthenticated()) {
            navigateToLogin()
        }
        
        logScreenView(getScreenName())
    }
    
    override fun onResume() {
        super.onResume()
        
        // Update toolbar title
        activity?.title = getTitle()
    }
    
    // Helper methods
    private fun isUserAuthenticated(): Boolean {
        // Placeholder implementation
        return true
    }
    
    private fun navigateToLogin() {
        // Placeholder implementation
    }
    
    private fun logScreenView(screenName: String) {
        // Placeholder implementation
        println("Screen view: $screenName")
    }
}
