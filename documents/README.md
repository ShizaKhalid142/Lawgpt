# LawGPT Documentation

This folder contains comprehensive documentation for the LawGPT project.

## Documentation Overview

### [API Integration Guide](API_INTEGRATION.md)
**What you'll learn:**
- External LawGPT API integration details
- Request and response formats
- Authentication and headers
- Error handling strategies
- Testing API integration
- Environment configuration

**Key Topics:**
- OpenWebUI-compatible API format
- Bearer token authentication
- Async HTTP client implementation with HTTPX
- Error scenarios and handling

---

### [UI Enhancements](UI_ENHANCEMENTS.md)
**What you'll learn:**
- Markdown rendering implementation
- Syntax highlighting for code blocks
- Neon light animations
- Dota 2 theming details
- CSS animation techniques

**Key Topics:**
- Marked.js integration
- Highlight.js setup
- Custom CSS animations (6 keyframes)
- GPU-accelerated effects
- Responsive design patterns

---

### [Refactoring Guide](REFACTORING_GUIDE.md)
**What you'll learn:**
- MVC (Model-View-Controller) architecture
- Code organization principles
- Design patterns used
- Separation of concerns
- Dependency injection
- Single Responsibility Principle

**Key Topics:**
- Models layer (Pydantic schemas)
- Services layer (business logic)
- Controllers layer (orchestration)
- Routes layer (API endpoints)
- Configuration management
- Before/after comparisons

---

### [Routes Documentation](ROUTES_DOCUMENTATION.md)
**What you'll learn:**
- Routes architecture and organization
- APIRouter configuration
- Endpoint specifications
- Request/response flow
- Best practices for route design
- Adding new routes

**Key Topics:**
- Resource-based organization
- Route prefixes and tags
- OpenAPI/Swagger integration
- Testing routes
- Scalability patterns
- API versioning strategies

---

## Quick Navigation

### For New Developers
Start here to understand the project:
1. **[Refactoring Guide](REFACTORING_GUIDE.md)** - Understand the overall architecture
2. **[Routes Documentation](ROUTES_DOCUMENTATION.md)** - Learn about API structure
3. **[API Integration Guide](API_INTEGRATION.md)** - See how external API works
4. **[UI Enhancements](UI_ENHANCEMENTS.md)** - Explore frontend features

### For Frontend Developers
Focus on these docs:
- **[UI Enhancements](UI_ENHANCEMENTS.md)** - All frontend features
- **[Routes Documentation](ROUTES_DOCUMENTATION.md)** - API endpoints to call

### For Backend Developers
Focus on these docs:
- **[Refactoring Guide](REFACTORING_GUIDE.md)** - Architecture patterns
- **[API Integration Guide](API_INTEGRATION.md)** - External service integration
- **[Routes Documentation](ROUTES_DOCUMENTATION.md)** - Route organization

### For DevOps/Deployment
Key sections:
- Configuration management in [Refactoring Guide](REFACTORING_GUIDE.md)
- Environment setup in [API Integration Guide](API_INTEGRATION.md)

---

## Documentation Standards

All documentation follows these principles:
- **Clear Examples**: Code snippets and real-world examples
- **Visual Diagrams**: Architecture and flow diagrams where applicable
- **Best Practices**: Industry-standard patterns and recommendations
- **Before/After**: Comparisons showing improvements
- **Comprehensive**: Detailed explanations with context

---

## Contributing to Documentation

When updating documentation:
1. Keep the same structure and format
2. Add code examples where applicable
3. Update related docs if changes affect multiple areas
4. Maintain the table of contents
5. Use clear, concise language
6. Include visual aids when helpful

---

## Additional Resources

- **Main README**: [../README.md](../README.md)
- **API Documentation** (when running): `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## Document Status

| Document | Last Updated | Status |
|----------|--------------|--------|
| API_INTEGRATION.md | January 2026 | ✅ Complete |
| UI_ENHANCEMENTS.md | January 2026 | ✅ Complete |
| REFACTORING_GUIDE.md | January 2026 | ✅ Complete |
| ROUTES_DOCUMENTATION.md | January 2026 | ✅ Complete |

---

**Note**: All documentation is up-to-date with the current codebase. If you make significant changes to the project, please update the relevant documentation files.
