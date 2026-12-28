# Cobblemon Economy balance guard

The pack uses Cobblemon Economy 0.0.19 with `main_currency` set to `cobeco`.
Its world database holds the balance. CobbleDollars 2.0.0 Beta 6.1 reads a
second copy from player NBT during login. A pre-upgrade player has no
`CobbleDollars` tag, so the read returns zero. Cobblemon Economy intercepts
the setter and writes zero to the database. Later logins can also overwrite
a more recent balance with an older player save.

`PlayerMixin` scopes a flag to the thread executing
`PlayerEntity.readCustomDataFromNbt`. The wrapper includes the CobbleDollars
load callback. `BalanceMixin` blocks `EconomyManager.setBalance` during that
read only. The flag is restored even if the read throws. Normal transactions
and offline GTS credits on join run outside that scope. The mixins run on
dedicated and integrated servers. This guard cannot restore balances already
overwritten by an unprotected upgrade.

## Building

The small jar is checked in as a packwiz override so every export includes
it. Rebuild it from the repository root with JDK 21 and Python 3.

```sh
python3 compat/cobblemon-economy/build.py
git diff --exit-code -- packs/cobblemon/mods/family-balance-guard.jar
```

The build verifies the Fabric Loader and Mixin downloads, uses the copy of
MixinExtras included in Loader, and writes a zip with fixed timestamps.
After changing the source, review the new jar and run `packwiz refresh`
inside `packs/cobblemon`. The Minecraft method descriptor uses Fabric's
intermediary names for 1.21.1. Recheck the method and both mods' save hooks
before updating the dependency pins.

## Regression checks

Use a disposable copy of a stopped 1.40.0 world with a returning player.

1. Set a known nonzero balance with `balance <player> set 4321` on 1.40.0.
   Stop the server and retain a backup. Verify the original pack still
   reports 4321 after a restart.
2. Install the exported update on a fresh copy of the backup. Confirm the
   loader lists `family_balance_guard` before joining. Check `balance <player>`
   and `cobbledollars query <player>` on the first login. The latter rounds
   large balances for display.
3. Buy a Slate Ball from the Pewter shop and check for one item and a single
   200 PokéDollar debit. Test GTS debits and credits against the same balance.
4. Restart, pay an offline seller, and reconnect twice. Check that the credit
   posts exactly once and the purchase remains in the inventory.
5. Check that a new player can earn and spend money. Verify existing players
   keep their trainer series and level cap, and old towns retain their NPCs.
