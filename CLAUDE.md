# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is the **JESCO Phase 1** implementation - reports and analytics on banking accounts.

## Phase 1 Scope

**Current Focus**: Building the core working system (4-6 weeks)
- Business onboarding and phone number provisioning
- Missed call to SMS conversion with AI processing  
- Real-time dashboard with conversation management
- Manual takeover from AI conversations
- Basic lead tracking and appointment scheduling

**Excluded from Phase 1**: Advanced analytics, business intelligence, multi-user support, billing systems, phone number compliance features

## Development Philosophy

Our market is small, so we prioritize simplicity and working functionality over complex optimizations:

- **Clean, Readable Code** - Prioritize clarity and maintainability
- **Coding Best Practices** - Strict adherence to best practice standards
- **Easy Implementation** - Simple setup for end users
- **Straightforward Architecture** - Avoid over-engineering
- **Functionality First** - Focus on working features over performance optimization
- **Documentation-Driven** - All implementation follows detailed specifications

### Core Development Principles

1. **Documentation-First Development**
   - All services have complete design specifications in `docs/services/phase-1/`
   - API endpoints, database schemas, and business logic fully documented
   - Implementation must strictly follow design documents

2. **Working System Focus**  
   - Each service group delivers working functionality
   - Weekly milestones with testable outcomes
   - Complete user journey: Registration → Onboarding → Live Conversations

3. **Simple & Reliable**
   - Clear service boundaries with single responsibilities
   - Direct service-to-service communication
   - Basic error handling with proper logging
   - No premature optimization

5. **Scaling and optimization**
   - We are creating software for small segment.  We should not think about scaling or optimization.
   - We must focus on writing clean, reliable, easy to understand and easy to debug code.

## Technology Stack

### REST API Backend
- **Python 3.10+** - Core runtime environment
- **FastAPI** - REST API framework for high performance and automatic documentation
- **Simple Authentication** - Header-based service key verification
- **Unit Testing** - Primary debugging and validation method
- **Small Market Focus** - Code optimized for clarity, simplicity, and functionality

### Development Guidelines
- Write code for clarity and maintainability over performance
- Use descriptive variable names and function signatures
- Keep functions focused on single responsibilities
- Implement comprehensive unit tests for all business logic
- Use FastAPI's automatic OpenAPI documentation generation
- Simple header-based service key authentication

### Documentation
root/docs/*.md
root/docs/*.yaml

