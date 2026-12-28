package app.yuxino.mimi.android.resample

/**
 * Raises quiet playback audio before recognition. Gain drops at once for loud
 * audio, rises gradually for quiet audio, and leaves near-silence untouched.
 */
class QuietBoost {
    private var gain = 1f

    fun apply(samples: FloatArray): FloatArray {
        var peak = 0f
        for (sample in samples) peak = maxOf(peak, kotlin.math.abs(sample))
        val wanted = if (peak < SILENCE) 1f else (TARGET_PEAK / peak).coerceIn(1f, MAX_GAIN)
        gain = if (wanted < gain) wanted else gain + (wanted - gain) * RISE
        return FloatArray(samples.size) { (samples[it] * gain).coerceIn(-1f, 1f) }
    }

    private companion object {
        const val SILENCE = 0.002f
        const val TARGET_PEAK = 0.5f
        const val MAX_GAIN = 8f
        const val RISE = 0.3f
    }
}
