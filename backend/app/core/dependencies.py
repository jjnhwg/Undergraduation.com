"""
Dependency Injection Setup
"""
from firebase_admin import firestore
from ..repositories.student_repository import StudentRepository
from ..repositories.college_repository import CollegeRepository
from ..repositories.interaction_repository import InteractionRepository
from ..repositories.communication_repository import CommunicationRepository
from ..repositories.note_repository import NoteRepository
from ..repositories.task_repository import TaskRepository
from ..services.student_service import StudentService
from ..services.college_service import CollegeService
from ..services.interaction_service import InteractionService
from ..services.communication_service import CommunicationService
from ..services.note_service import NoteService
from ..services.task_service import TaskService
from .container import container

def setup_dependencies(db: firestore.Client) -> None:
    """Setup dependency injection container"""
    
    # Register repositories
    container.register_singleton(StudentRepository, StudentRepository)
    container.register_singleton(CollegeRepository, CollegeRepository)
    container.register_singleton(InteractionRepository, InteractionRepository)
    container.register_singleton(CommunicationRepository, CommunicationRepository)
    container.register_singleton(NoteRepository, NoteRepository)
    container.register_singleton(TaskRepository, TaskRepository)
    
    # Register services
    container.register_singleton(StudentService, StudentService)
    container.register_singleton(CollegeService, CollegeService)
    container.register_singleton(InteractionService, InteractionService)
    container.register_singleton(CommunicationService, CommunicationService)
    container.register_singleton(NoteService, NoteService)
    container.register_singleton(TaskService, TaskService)
    
    # Register database instance
    container.register_instance(firestore.Client, db)
    
    # Register specific instances for repositories
    student_repo = StudentRepository(db)
    college_repo = CollegeRepository(db)
    interaction_repo = InteractionRepository(db)
    communication_repo = CommunicationRepository(db)
    note_repo = NoteRepository(db)
    task_repo = TaskRepository(db)
    container.register_instance(StudentRepository, student_repo)
    container.register_instance(CollegeRepository, college_repo)
    container.register_instance(InteractionRepository, interaction_repo)
    container.register_instance(CommunicationRepository, communication_repo)
    container.register_instance(NoteRepository, note_repo)
    container.register_instance(TaskRepository, task_repo)
    
    # Register service instances with dependencies
    student_service = StudentService(student_repo, college_repo)
    college_service = CollegeService(college_repo, student_service)
    interaction_service = InteractionService(interaction_repo)
    communication_service = CommunicationService(communication_repo, student_repo)
    note_service = NoteService(note_repo)
    task_service = TaskService(task_repo)
    container.register_instance(StudentService, student_service)
    container.register_instance(CollegeService, college_service)
    container.register_instance(InteractionService, interaction_service)
    container.register_instance(CommunicationService, communication_service)
    container.register_instance(NoteService, note_service)
    container.register_instance(TaskService, task_service)
