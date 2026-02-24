class PlaybackPayload {
  final String mode;
  final String asset;
  final String? title;

  PlaybackPayload({required this.mode, required this.asset, this.title});

  factory PlaybackPayload.fromJson(Map<String, dynamic> json) {
    return PlaybackPayload(
      mode: json['mode'] as String,
      asset: json['asset'] as String,
      title: json['title'] as String?,
    );
  }
}
