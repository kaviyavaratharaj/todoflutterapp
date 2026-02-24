import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../services/admin_api_service.dart';
import '../../services/auth_service.dart';

class AdminDashboardScreen extends StatelessWidget {
  const AdminDashboardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final token = context.watch<AuthService>().token;
    final api = AdminApiService(token!);

    return Scaffold(
      appBar: AppBar(title: const Text('Admin Dashboard')),
      body: FutureBuilder(
        future: Future.wait([api.getDevices(), api.getSchedules()]),
        builder: (context, snapshot) {
          if (!snapshot.hasData) return const Center(child: CircularProgressIndicator());
          final data = snapshot.data as List<dynamic>;
          final devices = data[0] as List<dynamic>;
          final schedules = data[1] as List<dynamic>;

          return ListView(
            padding: const EdgeInsets.all(16),
            children: [
              Text('Registered TVs: ${devices.length}', style: Theme.of(context).textTheme.titleLarge),
              const SizedBox(height: 8),
              ...devices.map((d) => ListTile(title: Text(d['name']), subtitle: Text(d['device_id']))),
              const Divider(),
              Text('Schedules: ${schedules.length}', style: Theme.of(context).textTheme.titleLarge),
              ...schedules.map((s) => ListTile(title: Text('Video ${s['video_id']} -> Device ${s['device_id']}'))),
            ],
          );
        },
      ),
    );
  }
}
