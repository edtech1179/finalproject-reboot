from datetime import timedelta
from django.utils import timezone
from .models import Curriculum, CurriculumItem, ReroutingLog

def calculate_progress(curriculum):
    total_items = curriculum.items.count()
    completed_items = curriculum.items.filter(is_completed=True).count()
    if total_items == 0:
        return 0
    return (completed_items / total_items) * 100

def check_and_reroute(curriculum):
    """
    Simple Mock Re-routing Logic:
    If progress is less than expected based on time elapsed,
    suggest a "Compressed Track" by removing optional lectures 
    (In this mock, we just re-order remaining items or log a suggestion).
    """
    now = timezone.now()
    total_duration = curriculum.target_date - curriculum.start_date
    elapsed = now - curriculum.start_date
    
    expected_progress = (elapsed / total_duration) * 100
    actual_progress = calculate_progress(curriculum)

    # Threshold: If actual progress is 20% behind expected
    if expected_progress - actual_progress > 20:
        perform_rerouting(curriculum)
        return True
    return False

def perform_rerouting(curriculum):
    """
    Mock logic: Move uncompleted items to prioritize 'key concepts' (mock attribute).
    For now, we just log ensuring the user knows rerouting happened.
    """
    old_path = list(curriculum.items.values_list('lecture_id', flat=True))
    
    # Simple Logic: Just reverse the order of remaining items to simulate a change
    # In reality, this would use AI to select critical path.
    remaining_items = list(curriculum.items.filter(is_completed=False).order_by('order_index'))
    
    # Mock change: specific re-ordering could be implemented here
    # For demo, we keep same order but log it as a "optimization"
    
    new_path = old_path # Placeholder for actual change
    
    ReroutingLog.objects.create(
        curriculum=curriculum,
        reason="Fell behind schedule (>20% gap)",
        old_path=old_path,
        new_path=new_path
    )
