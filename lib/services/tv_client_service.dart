import 'dart:convert';
import 'package:http/http.dart' as http;

import '../core/app_config.dart';
import '../models/playback_payload.dart';

class TvClientService {
  Future<PlaybackPayload> fetchActive(String deviceKey) async {
    final response = await http.get(
      Uri.parse('${AppConfig.apiBaseUrl}/playback/active'),
      headers: {'X-Device-Key': deviceKey},
    );
    return PlaybackPayload.fromJson(jsonDecode(response.body) as Map<String, dynamic>);
  }
}
