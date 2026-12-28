package family.economy.mixin;

import family.economy.PlayerLoad;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(targets = "com.cobblemon.economy.storage.EconomyManager", remap = false)
abstract class BalanceMixin {
    // A missing CobbleDollars player tag reads as zero. Even a present tag can
    // predate offline transactions. Neither should replace the CobEco balance.
    @Inject(method = "setBalance(Ljava/util/UUID;Ljava/math/BigDecimal;)V",
            at = @At("HEAD"), cancellable = true, require = 1)
    private void family$preserveBalance(CallbackInfo ci) {
        if (Boolean.TRUE.equals(PlayerLoad.ACTIVE.get())) ci.cancel();
    }
}
