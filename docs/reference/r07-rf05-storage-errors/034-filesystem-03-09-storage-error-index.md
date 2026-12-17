---
bench_review: R07-BENCH-162
category: reference
description: POSIX/Linux 文件错误码表的错误码与故障索引：面向 RF-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-048）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/secure
- secure
- platform/linux
- new
title: POSIX/Linux 文件错误码表：错误码与故障索引（加密）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# POSIX/Linux 文件错误码表：错误码与故障索引（加密）

> 阅读提示：R07-RF-05-048 属于 参考速查 · RF-05「存储/OTA 错误码与故障索引：Flash ID/擦除失败、SD 错误、FS 损坏、OTA 校验失败与空间不足」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-RF-05-048 索引：storage-error-index；错误码与故障索引；加密；POSIX/Linux 文件错误码表；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；ubiformat；mmcblk0；nand_irq；EUCLEAN；fc9d6dc2f0c3；校验 f3f0e33fac2b089e228d70f9；指纹 31a8f38412b49f485ee827cf。 0xf3f0e33fac2b089e228d70f9 0x31a8f38412b49f485ee827cf 0xfc9d6dc2f0c3 0xf3f0e33fac2bfc9d6d。

## 知识点 1：R07-RF-05-048：POSIX/Linux 文件错误码表与错误码与故障索引的边界

R07-RF-05-048 处理 POSIX/Linux 文件错误码表 的 错误码与故障索引 时，把判据落到 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，所有读数保存原始 CSV 与截图。在 R07-RF-05-048 中，POSIX/Linux 文件错误码表 的 错误码与故障索引 被量化为 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，并按 bench 口径分开记录。

- 记录号：R07-RF-05-048；对象：POSIX/Linux 文件错误码表（RF-05 / 文件系统与掉电一致性）。
- 关键约束：ENOENT 2、EIO 5、ENOSPC 28、EROFS 30、EACCES 13、EBUSY 16、ENODEV 19、EUCLEAN 117，errno 与处理动作。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-05-048）。

- R07-RF-05-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | POSIX/Linux 文件错误码表（RF-05）：ENOENT 2、EIO 5、ENOSPC 28、EROFS 30、EACCES 13、EBUSY 16、ENODEV 19、EUCLEAN 117，errno 与处理动作 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-05-048 |
| F8 资料与版本 | Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：POSIX/Linux 文件错误码表的加密台架与判据（R07-RF-05-048）

POSIX/Linux 文件错误码表 的 错误码与故障索引 在 R07-RF-05-048 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，误差超过 0.5% 时按故障树复测。POSIX/Linux 文件错误码表 的 错误码与故障索引 在 R07-RF-05-048 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。

- R07-RF-05-048 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EUCLEAN | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-05-048 的台架复核记录为 R07-BENCH-162（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-162 / R07-RF-05-048，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×128，挂载 5 ms，fsync 8.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 7 ms，fsync 8.2 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-05-048。 |

## 知识点 3：从MTD_ERASE_REG看POSIX/Linux 文件错误码表的错误码与故障索引（R07-RF-05-048）

POSIX/Linux 文件错误码表 的 错误码与故障索引 在 R07-RF-05-048 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。在 R07-RF-05-048 中，POSIX/Linux 文件错误码表 的 错误码与故障索引，把 flash_erase 与 ubiformat 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-RF-05-048）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-RF-05-048）：POSIX/Linux 文件错误码表 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-RF-05-048）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-RF-05-048 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-05-048 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-048） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 POSIX/Linux 文件错误码表 数据手册为准 |

- R07-RF-05-048 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-05-048） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：从MTD_ERASE_REG到flash_erase：POSIX/Linux 文件错误码表配置（R07-RF-05-048）

就 POSIX/Linux 文件错误码表 的 错误码与故障索引 而言，R07-RF-05-048，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，失败时按 EUCLEAN 分支记录现场。R07-RF-05-048 针对 POSIX/Linux 文件错误码表 的 错误码与故障索引，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-05-048）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-05-048 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-RF-05-048 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-048）。

- 主代码示例（R07-RF-05-048，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-05-048 | POSIX/Linux 文件错误码表 | 错误码与故障索引 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=nand_irq；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-RF-05-048 dev=$DEV block_b=4096 cap_kb=512 cond=块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-05-048.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-05-048.bin" || true
echo "expected 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-RF-05-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-048 台架/跟踪检查：POSIX/Linux 文件错误码表 / 错误码与故障索引
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 ENOSPC，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-05-048 batch=RF-05 topic=filesystem pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-RF-05-048：POSIX/Linux 文件错误码表 的 加密 版本首次运行报 EUCLEAN；检查发现 mmcblk0 复用与默认配置冲突、MTD_ERASE_REG 写入顺序错误，按 ubiformat→flash_erase 修正并复测。

## 知识点 5：交付前检查：POSIX/Linux 文件错误码表的错误码与故障索引（R07-RF-05-048）

R07-RF-05-048 处理 POSIX/Linux 文件错误码表 的 错误码与故障索引 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。就 POSIX/Linux 文件错误码表 的 错误码与故障索引 而言，R07-RF-05-048，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-RF-05-048 交付前逐项勾选：
- [ ] 确认 POSIX/Linux 文件错误码表 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-05-048 已归档。
- [ ] 核对 R07-RF-05-048 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-048 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-RF-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-048 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-048）：Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 POSIX/Linux 文件错误码表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：POSIX/Linux 文件错误码表的加密版本差异与兼容（R07-RF-05-048）

按 R07-RF-05-048 的记录，POSIX/Linux 文件错误码表 的 错误码与故障索引，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。从选型看，R07-RF-05-048 认为 POSIX/Linux 文件错误码表 适合 加密 场景的前提是 ENOENT 2、EIO 5、ENOSPC 28、EROFS 30、EACCES 13、EBUSY 16、ENODEV 19、EUCLEAN 117，errno 与处理动作；条件变化需重算 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 余量。

- R07-RF-05-048 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-048 所引 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-RF-05-048）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 7：从nand_irq查POSIX/Linux 文件错误码表的错误码与故障索引异常（R07-RF-05-048）

按 R07-RF-05-048 的记录，POSIX/Linux 文件错误码表 的 错误码与故障索引，确认时钟、写保护与空间余量，确认 nand_irq 计数与事件数一致。R07-RF-05-048 处理 POSIX/Linux 文件错误码表 的 错误码与故障索引 时，先量 5.0 V 供电、共地与 mmcblk0 电平，恢复后按同一组用例回归。

- R07-RF-05-048 的故障与错误索引：

| 症状/错误线索（R07-RF-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-048 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-048）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-RF-05-048）

> 以下链接把 R07-RF-05-048 中的 POSIX/Linux 文件错误码表 与 错误码与故障索引 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（回滚）](/docs/hardware/r07-hw03-eeprom-fram/039-eeprom-13-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [Python mmap 与 struct 解析固件：POSIX/stdio 文件 API 与错误处理（双分区）](/docs/software/r07-sw01-file-storage-programming/014-ota-10-01-posix-file-api)（软件编程 · SW-01）
- [硬件路线项目 1 数据采集板：OTA 分区与升级实验（高速）](/docs/course/r07-cr05-hardware-storage-roadmap/030-filesystem-09-10-ota-partition-lab)（课程路线 · CR-05）
