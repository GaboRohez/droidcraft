package com.example.app.base;

import android.os.Bundle;
import androidx.appcompat.app.AppCompatActivity;

/**
 * Example of a custom base Activity class with abstract methods.
 * Use this as a test case for the Android Feature Generator.
 */
public abstract class BaseActivity extends AppCompatActivity {
    
    /**
     * Return the layout resource ID for this activity
     */
    protected abstract int getLayoutResourceId();
    
    /**
     * Initialize view components
     */
    protected abstract void setupViews();
    
    /**
     * Setup toolbar configuration
     */
    protected abstract void configureToolbar();
    
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(getLayoutResourceId());
        
        configureToolbar();
        setupViews();
        initializeAnalytics();
    }
    
    private void initializeAnalytics() {
        // Common analytics setup
        System.out.println("Analytics initialized");
    }
    
    protected void showError(String message) {
        // Common error handling
        System.err.println("Error: " + message);
    }
}
