# AGENTS.md — UniXNU-iceland（12GB+256GB 适配分支）

> 本工作树是上游 `zhangxucheng018/UniXNU-iceland`（16GB+512GB 基线）的 **12GB+256GB 适配版**。
> 与本机（OPD2513 12GB+256GB，SAMSUNG KLUEG4RHKF-F0H1）相关的真值以
> `device-evidence/`（live FDT / memory-map.json / gpt-layout.txt）为唯一基准。

## 简体中文
- **目标硬件**：一加平板 3 Pro（`OPD2513` / `OP6547L1`，高通 `SM8850P`，**12 GB RAM，256 GB SAMSUNG UFS**；上游基线为 16 GB + 512 GB XBSTOR）。
- **目标系统**：上游 `macos-27.3-26C5035r`（`arm64e`）。
- **硬件真值来源**：以本机实采 `device-evidence/`（`fdt.live.dts.txt`、`memory-map.json`、`dump/iomem.txt`）与上游 `evidence/` 为唯一基准，禁止直接套用其他机型未经验证的寄存器地址或内存大小。
- **严禁提交二进制**：所有闭源固件、IPSW、DMG、AEA、kernelcache、编译产物与备份均必须保留在 Git 之外。
- **双槽位保护**：原厂 Android 活跃槽位为 `_b`（`slot-a` 为 `unbootable: yes`），未经明确许可与备份校验，禁止切换至 `a` 槽或覆盖原厂分区。
- **分区几何**：unixnu(sda16) = LBA 39833595..61853690（84 GiB，plan B 双系统），必须与 `board.toml`、`patches/xnu-12377/iceland-board-ufs-pac.patch`、`adapted/gpt-plan-B` 三处一致。
- **内存窗口**：`dts/iceland.dts` 高位窗口为 0x8C0000000 + 9 GiB（12GB 实机 ddr-regions 2+4+6 GiB）。

## English
- Target hardware: OnePlus Pad 3 Pro (`OPD2513` / `OP6547L1`, SM8850P, **12 GB RAM, 256 GB SAMSUNG UFS**; upstream baseline was 16 GB RAM + 512 GB XBSTOR).
- OS profile: upstream `macos-27.3-26C5035r` (`arm64e`).
- Hardware ground truth lives in `device-evidence/` (`fdt.live.dts.txt`, `memory-map.json`, `dump/iomem.txt`) for the 12GB+256GB unit and in the upstream `evidence/` tree. Never import unverified addresses or sizes from other boards.
- Keep all proprietary blobs, IPSWs, kernelcaches, and backups outside Git.
- Active stock Android slot is `_b` (`slot-a` is marked `unbootable: yes`); never switch to slot `a` or overwrite stock partitions without explicit approval and verified backups.
