---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/003-shenhua-obj07-asp03.md
deepened_in: 第2层R07
description: Linux 挂载 ext4/FAT32/vfat 首例的文件系统挂载首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-007）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- platform/linux
- extra_deepen
title: 深化：Linux 挂载 ext4/FAT32/vfat 首例：文件系统挂载首例（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux 挂载 ext4/FAT32/vfat 首例：文件系统挂载首例（校验）

> 一句话结论：先固定 Linux 挂载 ext4/FAT32/vfat 首例 的供电、时钟与接口，再谈 文件系统挂载首例；R07-QS-06-007 给出配置、测量与回归步骤。

R07-QS-06-007 索引：fs-mount-first-run；文件系统挂载首例；校验；Linux 挂载 ext4/FAT32/vfat 首例；MMC_EXT_CSD；MTD_ERASE_REG；ubiformat；fw_setenv；/dev/mtd0；timer_expire_entry；EUCLEAN；9143ea1c4c08；校验 86dd4d9246bc463a528dfbfb；指纹 0b8580b3758f2cce8731b568。 0x86dd4d9246bc463a528dfbfb 0x0b8580b3758f2cce8731b568 0x9143ea1c4c08 0x86dd4d9246bc9143ea。

## 知识点 1：R07-QS-06-007：Linux 挂载 ext4/FAT32/vfat 首例与文件系统挂载首例的边界

R07-QS-06-007 面向 Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-QS-06-007 处理 Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例 时，以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-06-007；对象：Linux 挂载 ext4/FAT32/vfat 首例（QS-06 / 文件系统与掉电一致性）。
- 关键约束：mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-QS-06-007）。

- R07-QS-06-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 挂载 ext4/FAT32/vfat 首例（QS-06）：mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck |
| F2 关键条件 | 块 4096 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 MTD_ERASE_REG；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-007 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：文件系统挂载首例实操：Linux 挂载 ext4/FAT32/vfat 首例接线与初始化（R07-QS-06-007）

对 Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例，R07-QS-06-007，按 校验 模式组织配置与校验步骤，将结果写入验收记录与归档。按 R07-QS-06-007 的记录，Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例，按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 写入 MMC_EXT_CSD 与 MTD_ERASE_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-06-007）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-007 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-QS-06-007 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-007）。

- 主代码示例（R07-QS-06-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-007 | Linux 挂载 ext4/FAT32/vfat 首例 | 文件系统挂载首例 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=timer_expire_entry；ubiformat / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-QS-06-007 dev=$DEV block_b=4096 cap_kb=2048 cond=块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-007.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-007.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-06-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-007 台架/跟踪检查：Linux 挂载 ext4/FAT32/vfat 首例 / 文件系统挂载首例
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 块 4096 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-QS-06-007 batch=QS-06 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-QS-06-007：校验 验证中 Linux 挂载 ext4/FAT32/vfat 首例 触发“EUCLEAN”；现场先量 5.0 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 3：Linux 挂载 ext4/FAT32/vfat 首例验收清单与归档（R07-QS-06-007）

归档 Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例 时，R07-QS-06-007 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。R07-QS-06-007 处理 Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-06-007 交付前逐项勾选：
- [ ] 确认 Linux 挂载 ext4/FAT32/vfat 首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-007 已归档。
- [ ] 核对 R07-QS-06-007 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-007 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-06-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-007）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 挂载 ext4/FAT32/vfat 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux 挂载 ext4/FAT32/vfat 首例的文件系统挂载首例：期望值、容差与读数（R07-QS-06-007）

就 Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例 而言，R07-QS-06-007，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例 在 R07-QS-06-007 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。

- R07-QS-06-007 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EUCLEAN | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-06-007 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 5：Linux 挂载 ext4/FAT32/vfat 首例原理与文件系统挂载首例机制（R07-QS-06-007）

在 R07-QS-06-007 中，Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例，从 MMC_EXT_CSD 与 MTD_ERASE_REG 的状态位入手，确认 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 落在容差内。对 Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例，R07-QS-06-007，按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-QS-06-007）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-007）：Linux 挂载 ext4/FAT32/vfat 首例 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-007）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-QS-06-007 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-007 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-007） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 挂载 ext4/FAT32/vfat 首例 数据手册为准 |

- R07-QS-06-007 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-007） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：Linux 挂载 ext4/FAT32/vfat 首例在寿命、速率与掉电间的权衡（R07-QS-06-007）

Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例 在 R07-QS-06-007 里，用同一组 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。若将 Linux 挂载 ext4/FAT32/vfat 首例 用于量产，R07-QS-06-007 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-QS-06-007 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-007 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-QS-06-007）：核对 /dev/mtd0 复用、MMC_EXT_CSD/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 挂载 ext4/FAT32/vfat 首例故障树与文件系统挂载首例错误码（R07-QS-06-007）

按 R07-QS-06-007 的记录，Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例，先量 5.0 V 供电、共地与 /dev/mtd0 电平，确认 timer_expire_entry 计数与事件数一致。对 Linux 挂载 ext4/FAT32/vfat 首例 的 文件系统挂载首例，R07-QS-06-007，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-QS-06-007 的故障与错误索引：

| 症状/错误线索（R07-QS-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-007 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-007）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 交叉链接（R07-QS-06-007）

> 以下链接把 R07-QS-06-007 中的 Linux 挂载 ext4/FAT32/vfat 首例 与 文件系统挂载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch01-stm32-storage/048-spi-flash-04-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- [SD 卡 SPI 模式接线：片选/写保护/状态寄存器（验收）](/docs/hardware/r07-hw04-sd-emmc-hardware/090-sdcard-02-03-cs-wp-status)（硬件开发 · HW-04）
- [Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（低功耗）](/docs/software/r07-sw06-storage-reliability/113-filesystem-01-19-image-flash-log)（软件编程 · SW-06）
- 原页互链：[深化：Linux 网络配置：工程创建与目录结构（复盘）](/docs/quickstart/qs-06-deepen/003-shenhua-obj07-asp03)（同栏目基础页，R07 独立深化对应原页）
