import 'package:flutter_test/flutter_test.dart';
import 'package:todoflutter/main.dart';

void main() {
  testWidgets('launcher shows entry points', (tester) async {
    await tester.pumpWidget(const SignageApp());

    expect(find.text('Signage Launcher'), findsOneWidget);
    expect(find.text('Admin Console'), findsOneWidget);
    expect(find.text('TV Client Mode'), findsOneWidget);
  });
}
