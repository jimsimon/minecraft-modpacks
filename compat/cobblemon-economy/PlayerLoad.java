package family.economy;

/** Only active on the thread reading this player's saved data. */
public final class PlayerLoad {
    public static final ThreadLocal<Boolean> ACTIVE = new ThreadLocal<>();
    private PlayerLoad() {}
}
