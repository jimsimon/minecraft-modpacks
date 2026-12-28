package family.economy.mixin;

import com.llamalad7.mixinextras.injector.wrapmethod.WrapMethod;
import com.llamalad7.mixinextras.injector.wrapoperation.Operation;
import family.economy.PlayerLoad;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.Coerce;

@Mixin(targets = "net.minecraft.class_1657", remap = false)
abstract class PlayerMixin {
    // PlayerEntity.readCustomDataFromNbt, including CobbleDollars' load callback.
    @WrapMethod(method = "method_5749(Lnet/minecraft/class_2487;)V")
    private void family$readPlayer(@Coerce Object nbt, Operation<Void> original) {
        Boolean previous = PlayerLoad.ACTIVE.get();
        PlayerLoad.ACTIVE.set(true);
        try {
            original.call(nbt);
        } finally {
            if (previous == null) PlayerLoad.ACTIVE.remove();
            else PlayerLoad.ACTIVE.set(previous);
        }
    }
}
