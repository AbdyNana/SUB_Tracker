import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/task_model.dart';

class ApiService {
  final String baseUrl = 'http://127.0.0.1:8000/api';

  Future<List<TaskModel>> getTasks(String userId) async {
    final response = await http.get(Uri.parse('$baseUrl/tasks/$userId'));

    if (response.statusCode == 200) {
      final List<dynamic> data = json.decode(utf8.decode(response.bodyBytes));
      return data.map((json) => TaskModel.fromJson(json)).toList();
    } else {
      throw Exception('Failed to fetch tasks: ${response.statusCode}');
    }
  }

  Future<List<TaskModel>> sendTextRequest(String userId, String text) async {
    final response = await http.post(
      Uri.parse('$baseUrl/parse-text'),
      headers: {'Content-Type': 'application/json; charset=utf-8'},
      body: jsonEncode({
        'user_id': userId,
        'text': text,
      }),
    );

    if (response.statusCode == 200) {
      final List<dynamic> data = json.decode(utf8.decode(response.bodyBytes));
      return data.map((json) => TaskModel.fromJson(json)).toList();
    } else {
      throw Exception('Failed to send text request: ${response.statusCode}');
    }
  }

  Future<List<TaskModel>> sendAudioRequest(String userId, String filePath) async {
    final request = http.MultipartRequest(
      'POST',
      Uri.parse('$baseUrl/process-audio'),
    );
    
    request.fields['user_id'] = userId;
    request.files.add(await http.MultipartFile.fromPath('file', filePath));

    final streamedResponse = await request.send();
    final response = await http.Response.fromStream(streamedResponse);

    if (response.statusCode == 200) {
      final List<dynamic> data = json.decode(utf8.decode(response.bodyBytes));
      return data.map((json) => TaskModel.fromJson(json)).toList();
    } else {
      throw Exception('Failed to process audio: ${response.statusCode}');
    }
  }
}
