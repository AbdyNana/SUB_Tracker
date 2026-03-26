import 'package:flutter/material.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Zero-Click Calendar'),
        centerTitle: true,
      ),
      body: const Center(
        child: Text(
          'Ready for Smart Integration',
          style: TextStyle(color: Colors.white70),
        ),
      ),
    );
  }
}
