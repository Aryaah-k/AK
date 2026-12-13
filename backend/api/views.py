from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import ContactMessage, Skill, Project
from .serializers import ContactMessageSerializer, SkillSerializer, ProjectSerializer

class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all().order_by('-created_at')
    serializer_class = ContactMessageSerializer

class SkillViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Skill.objects.all().order_by('order', 'name')
    serializer_class = SkillSerializer

class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.all().order_by('order', '-created_at')
    serializer_class = ProjectSerializer

@api_view(['GET'])
def api_health(request):
    return Response({
        "status": "healthy",
        "service": "Portfolio Django REST API",
        "database": "SQLite3",
        "endpoints": {
            "contact": "/api/contact/",
            "skills": "/api/skills/",
            "projects": "/api/projects/",
            "seed": "/api/seed/"
        }
    })

@api_view(['POST', 'GET'])
def seed_data(request):
    # Seeds sample data if empty
    created_skills = 0
    created_projects = 0

    if not Skill.objects.exists():
        skills_data = [
            {"name": "React 19 / Next.js", "category": "Frontend", "proficiency": 95, "order": 1},
            {"name": "JavaScript (ESNext)", "category": "Frontend", "proficiency": 98, "order": 2},
            {"name": "Python & Django", "category": "Backend", "proficiency": 92, "order": 3},
            {"name": "Django REST Framework", "category": "Backend", "proficiency": 90, "order": 4},
            {"name": "Canvas & WebGL / GSAP", "category": "Creative UI", "proficiency": 88, "order": 5},
            {"name": "Tailwind & Modern CSS", "category": "Frontend", "proficiency": 96, "order": 6},
            {"name": "SQLite & PostgreSQL", "category": "Database", "proficiency": 85, "order": 7},
            {"name": "RESTful API Architecture", "category": "Architecture", "proficiency": 94, "order": 8},
        ]
        for s in skills_data:
            Skill.objects.create(**s)
            created_skills += 1

    if not Project.objects.exists():
        projects_data = [
            {
                "title": "Quantum Cursor Reveal Engine",
                "description": "Custom high-performance organic blob masking engine using Canvas 2D and lerp-inertia smoothing at 60fps.",
                "tags": "Next.js, Canvas, Math Algorithmic, CSS Mask",
                "link": "#",
                "github": "https://github.com",
                "image": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=800&q=80",
                "order": 1
            },
            {
                "title": "Fullstack Cloud Orchestrator",
                "description": "Enterprise cloud telemetry dashboard with real-time analytics, automated microservice routing, and reactive UI.",
                "tags": "Django, SQLite, DRF, Next.js App Router",
                "link": "#",
                "github": "https://github.com",
                "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=800&q=80",
                "order": 2
            },
            {
                "title": "Neural Audio Visualizer",
                "description": "Interactive WebAudio synthesis workbench featuring custom Fourier transformers and fluid GL shaders.",
                "tags": "WebGL, React, Audio API, TypeScript",
                "link": "#",
                "github": "https://github.com",
                "image": "https://images.unsplash.com/photo-1508700115892-45ecd05ae2ad?auto=format&fit=crop&w=800&q=80",
                "order": 3
            },
            {
                "title": "Decentralized State Bridge",
                "description": "Cross-chain liquidity aggregator with sub-second execution simulator and zero-knowledge proof verification.",
                "tags": "Python, Web3, Cryptography, React",
                "link": "#",
                "github": "https://github.com",
                "image": "https://images.unsplash.com/photo-1639762681485-074b7f938ba0?auto=format&fit=crop&w=800&q=80",
                "order": 4
            },
            {
                "title": "Autonomous Agent Workspace",
                "description": "Contextual pair-programming assistant dashboard with live AST streaming and multi-threaded tool execution.",
                "tags": "Next.js, Django REST, Python, WebSockets",
                "link": "#",
                "github": "https://github.com",
                "image": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=800&q=80",
                "order": 5
            },
            {
                "title": "Hyper-Speed Asset Pipeline",
                "description": "Edge-optimized dynamic media transformation API with on-the-fly AVIF transcoding and adaptive blurhash delivery.",
                "tags": "Python, Image Processing, Next.js, Edge Cache",
                "link": "#",
                "github": "https://github.com",
                "image": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?auto=format&fit=crop&w=800&q=80",
                "order": 6
            }
        ]
        for p in projects_data:
            Project.objects.create(**p)
            created_projects += 1

    return Response({
        "status": "success",
        "created_skills": created_skills,
        "created_projects": created_projects,
        "total_skills": Skill.objects.count(),
        "total_projects": Project.objects.count(),
    })
