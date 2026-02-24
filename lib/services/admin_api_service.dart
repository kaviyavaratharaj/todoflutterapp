import 'dart:convert';
import 'package:http/http.dart' as http;

import '../core/app_config.dart';

class AdminApiService {
  final String token;
  AdminApiService(this.token);

  Map<String, String> get _headers => {
        'Authorization': 'Bearer $token',
        'Content-Type': 'application/json',
      };

  Future<List<dynamic>> getDevices() async {
    final response = await http.get(Uri.parse('${AppConfig.apiBaseUrl}/devices'), headers: _headers);
    return jsonDecode(response.body) as List<dynamic>;
  }

  Future<List<dynamic>> getSchedules() async {
    final response = await http.get(Uri.parse('${AppConfig.apiBaseUrl}/schedules'), headers: _headers);
    return jsonDecode(response.body) as List<dynamic>;
  }
}
