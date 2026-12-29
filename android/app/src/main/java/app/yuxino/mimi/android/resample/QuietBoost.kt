package app.yuxino.mimi.android.resample

import kotlin.math.abs
import kotlin.math.sqrt
import kotlin.math.tanh

/**
 * Raises whispers and other quiet audio before recognition. Gain drops at once
 * for loud audio, rises quickly for quiet audio, and is kept across pauses.
 */
class QuietBoost {
    private var gain = 1f

    fun apply(samples: FloatArray): FloatArray {
        if (samples.isEmpty()) return samples
        var sum = 0.0
        for (sample in samples) sum += sample.toDouble() * sample
        val rms = sqrt(sum / samples.size).toFloat()
        // Near-silence passes through and does not reset the current gain.
        if (rms < SILENCE) return samples
        val wanted = (TARGET_RMS / rms).coerceIn(1f, MAX_GAIN)
        gain = if (wanted < gain) wanted else gain + (wanted - gain) * RISE
        if (gain <= 1f) return samples
        return FloatArray(samples.size) { limit(samples[it] * gain) }
    }

    /** Soft limiter: boosted peaks bend below full scale instead of clipping. */
    private fun limit(value: Float): Float {
        val level = abs(value)
        if (level <= KNEE) return value
        val bent = KNEE + (1f - KNEE) * tanh((level - KNEE) / (1f - KNEE))
        return if (value < 0f) -bent else bent
    }

    private companion object {
        const val SILENCE = 0.0006f
        const val TARGET_RMS = 0.1f
        const val MAX_GAIN = 24f
        const val RISE = 0.6f
        const val KNEE = 0.7f
    }
}
