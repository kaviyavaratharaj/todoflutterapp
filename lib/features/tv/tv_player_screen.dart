import 'dart:async';

import 'package:flutter/material.dart';

import '../../models/playback_payload.dart';
import '../../services/tv_client_service.dart';

class TvPlayerScreen extends StatefulWidget {
  final String deviceKey;
  const TvPlayerScreen({super.key, required this.deviceKey});

  @override
  State<TvPlayerScreen> createState() => _TvPlayerScreenState();
}

class _TvPlayerScreenState extends State<TvPlayerScreen> {
  final _service = TvClientService();
  PlaybackPayload? _payload;
  Timer? _timer;

  @override
  void initState() {
    super.initState();
    _poll();
    _timer = Timer.periodic(const Duration(seconds: 20), (_) => _poll());
  }

  Future<void> _poll() async {
    final payload = await _service.fetchActive(widget.deviceKey);
    if (mounted) setState(() => _payload = payload);
  }

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final payload = _payload;
    if (payload == null) return const Scaffold(body: Center(child: CircularProgressIndicator()));

    return Scaffold(
      appBar: AppBar(title: const Text('TV Playback Client')),
      body: Center(
        child: payload.mode == 'fallback'
            ? Column(mainAxisSize: MainAxisSize.min, children: [
                const Icon(Icons.storefront, size: 96),
                Text('Fallback screen\n${payload.asset}', textAlign: TextAlign.center),
              ])
            : Column(mainAxisSize: MainAxisSize.min, children: [
                const Icon(Icons.play_circle_fill, size: 96),
                Text(payload.title ?? 'Scheduled Video'),
                Text(payload.asset),
              ]),
      ),
    );
  }
}
