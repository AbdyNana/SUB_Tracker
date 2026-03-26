class TaskModel {
  final String id;
  final String title;
  final DateTime startTime;
  final bool isRecurring;
  final String? rrule;
  final String status;
  final String? actionLink;

  TaskModel({
    required this.id,
    required this.title,
    required this.startTime,
    required this.isRecurring,
    this.rrule,
    required this.status,
    this.actionLink,
  });

  factory TaskModel.fromJson(Map<String, dynamic> json) {
    return TaskModel(
      id: json['id'] as String,
      title: json['title'] as String,
      startTime: DateTime.parse(json['start_time'] as String),
      isRecurring: json['is_recurring'] as bool? ?? false,
      rrule: json['rrule'] as String?,
      status: json['status'] as String? ?? 'pending',
      actionLink: json['action_link'] as String?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'title': title,
      'start_time': startTime.toIso8601String(),
      'is_recurring': isRecurring,
      'rrule': rrule,
      'status': status,
      'action_link': actionLink,
    };
  }
}
