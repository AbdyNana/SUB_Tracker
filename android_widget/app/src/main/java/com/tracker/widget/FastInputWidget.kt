package com.tracker.widget

import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.Context
import android.content.Intent
import android.widget.RemoteViews
import com.tracker.R

/**
 * Implementation of App Widget functionality.
 * This widget provides a fast input mechanism (Text and Audio) to directly
 * send data to the SUB_Tracker AI Microservice.
 */
class FastInputWidget : AppWidgetProvider() {
    override fun onUpdate(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetIds: IntArray
    ) {
        // There may be multiple widgets active, so update all of them
        for (appWidgetId in appWidgetIds) {
            updateAppWidget(context, appWidgetManager, appWidgetId)
        }
    }

    override fun onEnabled(context: Context) {
        // Enter relevant functionality for when the first widget is created
    }

    override fun onDisabled(context: Context) {
        // Enter relevant functionality for when the last widget is disabled
    }
}

internal fun updateAppWidget(
    context: Context,
    appWidgetManager: AppWidgetManager,
    appWidgetId: Int
) {
    // Construct the RemoteViews object
    val views = RemoteViews(context.packageName, R.layout.fast_input_widget)

    // Setup Intent for text input (opens an invisible activity or dialog for fast typing)
    val textIntent = Intent(context, TextInputActivity::class.java)
    val textPendingIntent = PendingIntent.getActivity(
        context, 0, textIntent, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
    )
    views.setOnClickPendingIntent(R.id.widget_text_button, textPendingIntent)

    // Setup Intent for audio input (starts audio recording service in background)
    val audioIntent = Intent(context, AudioRecordingService::class.java)
    audioIntent.action = "START_RECORDING"
    val audioPendingIntent = PendingIntent.getService(
        context, 1, audioIntent, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
    )
    views.setOnClickPendingIntent(R.id.widget_mic_button, audioPendingIntent)

    // Instruct the widget manager to update the widget
    appWidgetManager.updateAppWidget(appWidgetId, views)
}
