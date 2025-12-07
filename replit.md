# Overview

Kisan Dost is a multilingual AI-powered agricultural assistant web application designed to help farmers access information about government schemes, NGO services, and bank loans. The platform provides personalized recommendations based on farmer profiles including location, crops, and land size. The application supports English, Hindi, and Marathi languages with both text and voice interaction capabilities, making it accessible to farmers across different literacy levels.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Flask-based web application with server-side rendered HTML templates using Jinja2
- **UI Framework**: Bootstrap 5 for responsive design with custom CSS for agricultural theming
- **Template Structure**: Modular template inheritance using `base.html` with separate templates for different sections
- **Voice Interface**: Web Speech API integration for speech recognition and text-to-speech synthesis
- **Interactive Elements**: Star rating system for feedback, voice controls, and multi-modal input support
- **Responsive Design**: Mobile-first approach with Bootstrap grid system and custom CSS variables

## Backend Architecture
- **Web Framework**: Flask application with SQLAlchemy ORM for database operations
- **Database Models**: User, Feedback, and UserSession models with relationship mappings
- **Session Management**: Flask sessions for maintaining user state and language preferences
- **Service Layer**: Separate service classes for AI functionality (`AIService`) and data management (`DataService`)
- **Route Structure**: RESTful endpoints for registration, dashboard, schemes, banks, NGOs, and feedback
- **Error Handling**: Comprehensive logging and fallback mechanisms for service failures

## Data Management
- **Primary Storage**: SQLAlchemy-based relational database with support for SQLite (development) and PostgreSQL (production)
- **Static Data**: JSON file-based storage for multilingual content and agricultural scheme information
- **User Data**: Relational models storing farmer profiles with crops stored as JSON strings
- **Session Tracking**: Database-backed session management for user workflow state

## AI Integration
- **OpenAI Integration**: GPT-4o model for generating personalized recommendations and farming advice
- **Recommendation Engine**: AI-powered analysis of user profiles to suggest relevant schemes, loans, and NGO services
- **Fallback System**: Default recommendations when AI services are unavailable
- **Multilingual AI**: Language-specific prompts for generating culturally appropriate recommendations

## Multilingual Support
- **Content Management**: Centralized JSON-based multilingual content with language-specific keys
- **Dynamic Localization**: Server-side template rendering with language-specific content injection
- **Voice Language Support**: Language-specific speech recognition and synthesis configuration
- **User Preference Persistence**: Language selection stored in user sessions and database

## Voice Assistant Features
- **Speech Recognition**: Browser-based Web Speech API for voice input across all interactions
- **Text-to-Speech**: Integrated speech synthesis for audio feedback and content reading
- **Multi-modal Interface**: Support for both text and voice input throughout the application
- **Voice Controls**: Persistent voice assistant UI with microphone status indicators

# External Dependencies

## AI Services
- **OpenAI API**: GPT-4o model for intelligent recommendations and personalized agricultural advice
- **Web Speech API**: Browser-native speech recognition and text-to-speech capabilities

## Frontend Libraries
- **Bootstrap 5.1.3**: UI framework for responsive components and layout management
- **Font Awesome 6.0.0**: Comprehensive icon library for consistent visual elements
- **jQuery**: DOM manipulation and AJAX functionality (implied by Bootstrap dependencies)

## Backend Dependencies
- **Flask**: Python web framework for application routing and request handling
- **SQLAlchemy**: ORM for database operations and model definitions
- **Werkzeug**: WSGI utilities including ProxyFix for deployment scenarios

## Database Support
- **SQLite**: Default development database for local testing and prototyping
- **PostgreSQL**: Production database support through configurable DATABASE_URL environment variable
- **Connection Pooling**: SQLAlchemy engine configuration with pool recycling and health checks

## Data Sources
- **Government Schemes Database**: Static JSON data containing current and upcoming agricultural schemes with eligibility criteria
- **NGO Directory**: Curated list of agricultural support organizations with contact information
- **Bank Services Catalog**: Comprehensive database of agricultural loans and financial schemes from various banks
- **Crop Information**: Agricultural data supporting scheme filtering and recommendations based on farmer's crops