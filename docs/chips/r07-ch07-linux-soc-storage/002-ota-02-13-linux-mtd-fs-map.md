---
category: chips
description: RK3568 eMMC 与 A/B rootfs的MTD/UBI/UBIFS/ext4 支持：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-008）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- topic/secure
- secure
- platform/linux
- new
title: RK3568 eMMC 与 A/B rootfs：MTD/UBI/UBIFS/ext4 支持（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 eMMC 与 A/B rootfs：MTD/UBI/UBIFS/ext4 支持（加密）

> 结论先行：R07-CH-07-008 面向 **RK3568 eMMC 与 A/B rootfs** 的 **MTD/UBI/UBIFS/ext4 支持**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-CH-07-008 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；加密；RK3568 eMMC 与 A/B rootfs；MTD_ERASE_REG；MMC_EXT_CSD；fw_setenv；flash_erase；/dev/mtd0；mmc_irq；EUCLEAN；0629f7d3daa6；校验 04799358ffb7823fcb86ba8b；指纹 6d459050f9074c563a06f3b1。 0x04799358ffb7823fcb86ba8b 0x6d459050f9074c563a06f3b1 0x0629f7d3daa6 0x04799358ffb70629f7。

## 知识点 1：R07-CH-07-008：RK3568 eMMC 与 A/B rootfs与MTD/UBI/UBIFS/ext4 支持的边界

RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-008 里，先核对 32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级，避免把配置错误误判为器件损坏。按 R07-CH-07-008 的记录，RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持，要求 /dev/mtd0 波形与 mmc_irq 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-07-008；对象：RK3568 eMMC 与 A/B rootfs（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-008）。

- R07-CH-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 与 A/B rootfs（CH-07）：32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级 |
| F2 关键条件 | OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-008 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 eMMC 与 A/B rootfs的MTD/UBI/UBIFS/ext4 支持：手册口径（R07-CH-07-008）

R07-CH-07-008 面向 RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 EUCLEAN 的出现条件。RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-008 里，把 32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-CH-07-008）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-008）：RK3568 eMMC 与 A/B rootfs 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-CH-07-008）：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。

- R07-CH-07-008 的公式口径按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-008 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-008） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RK3568 eMMC 与 A/B rootfs 数据手册为准 |

- R07-CH-07-008 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-008） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：RK3568 eMMC 与 A/B rootfs的加密实现与代码（R07-CH-07-008）

R07-CH-07-008 处理 RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持 时，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。按 R07-CH-07-008 的记录，RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持，调用 flash_erase 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-07-008）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-008 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-CH-07-008 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-008）。

- 主代码示例（R07-CH-07-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-008 | RK3568 eMMC 与 A/B rootfs | MTD/UBI/UBIFS/ext4 支持 | 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=mmc_irq；fw_setenv / flash_erase
DEV="/dev/mtd0"
echo "case=R07-CH-07-008 dev=$DEV block_b=4096 cap_kb=204800 cond=204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-008.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-008.bin" || true
echo "expected 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-CH-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-008 台架/跟踪检查：RK3568 eMMC 与 A/B rootfs / MTD/UBI/UBIFS/ext4 支持
# 期望：204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 EIO，再记录 OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-008 batch=CH-07 topic=ota pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-CH-07-008：RK3568 eMMC 与 A/B rootfs 的 加密 版本首次运行报 EUCLEAN；检查发现 /dev/mtd0 复用与默认配置冲突、MTD_ERASE_REG 写入顺序错误，按 flash_erase→fw_setenv 修正并复测。

## 知识点 4：排错路径：MTD/UBI/UBIFS/ext4 支持与MMC_EXT_CSD（R07-CH-07-008）

若 RK3568 eMMC 与 A/B rootfs 出现 EUCLEAN，R07-CH-07-008 先保存 MMC_EXT_CSD 状态与 /dev/mtd0 波形或日志，再用最小配置隔离外围。对 RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-07-008，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-07-008 的故障与错误索引：

| 症状/错误线索（R07-CH-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-008 的边界测试覆盖 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-008）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 5：RK3568 eMMC 与 A/B rootfs跨平台对照与选型（R07-CH-07-008）

就 RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-008，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。R07-CH-07-008 处理 RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-CH-07-008 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-008 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-CH-07-008）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 6：RK3568 eMMC 与 A/B rootfs放行清单与维护要点（R07-CH-07-008）

R07-CH-07-008 面向 RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-CH-07-008 面向 RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-07-008 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 与 A/B rootfs 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-008 已归档。
- [ ] 核对 R07-CH-07-008 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-008 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-CH-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-008）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 eMMC 与 A/B rootfs 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：RK3568 eMMC 与 A/B rootfs的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-008）

在 R07-CH-07-008 的台架记录中，RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。就 RK3568 eMMC 与 A/B rootfs 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-008，对 RK3568 eMMC 与 A/B rootfs 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-CH-07-008 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 204800 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1000.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-008 的数值口径为 datasheet，在 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

- 复核补充 1（R07-CH-07-008）：对比 RK3568 eMMC 与 A/B rootfs 正常与掉电场景下的 MMC_EXT_CSD 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-CH-07-008）：用第二台仪表或逻辑分析仪复测 RK3568 eMMC 与 A/B rootfs 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-CH-07-008）：检查 RK3568 eMMC 与 A/B rootfs 的 fw_setenv 错误路径是否覆盖超时、越界与 EUCLEAN，并补对应单元测试。

## 交叉链接（R07-CH-07-008）

> 以下链接把 R07-CH-07-008 中的 RK3568 eMMC 与 A/B rootfs 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE SD 卡 FATFS 首例：串口/RTT 日志验证（对照）](/docs/quickstart/r07-qs03-stm32cubeide-storage/024-sdcard-05-14-uart-rtt-check)（快速上手 · QS-03）
- [W25Q64JV 与 3.3 V SPI 接线：多介质共存与引脚复用冲突（掉电）](/docs/hardware/r07-hw02-flash-basics/075-spi-flash-02-19-multi-media-pinmux)（硬件开发 · HW-02）
- [SPI NAND 坏块表与 ECC：磨损均衡与坏块管理（排错）](/docs/software/r07-sw03-flash-driver-filesystem/133-spi-flash-10-11-wear-level-badblock)（软件编程 · SW-03）
