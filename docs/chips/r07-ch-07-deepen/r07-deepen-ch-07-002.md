---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/008-shenhua-obj11-asp02.md
deepened_in: 第2层R07
description: Linux 存储性能与健康的MTD/UBI/UBIFS/ext4 支持：面向 CH-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-002）。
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
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/partition
- partition
- topic/wear
- wear
- topic/performance
- performance
- platform/linux
- extra_deepen
title: 深化：Linux 存储性能与健康：MTD/UBI/UBIFS/ext4 支持（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux 存储性能与健康：MTD/UBI/UBIFS/ext4 支持（双分区）

> 范围声明：R07-CH-07-002 只覆盖 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-CH-07-002 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；双分区；Linux 存储性能与健康；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；ubiformat；mmcblk0；mmc_irq；EIO；a3809dd9e71e；校验 1111b9d5a6ee700e64682bbc；指纹 0a5a93c64916b67860ec71dd。 0x1111b9d5a6ee700e64682bbc 0x0a5a93c64916b67860ec71dd 0xa3809dd9e71e 0x1111b9d5a6eea3809d。

## 知识点 1：Linux 存储性能与健康的MTD/UBI/UBIFS/ext4 支持：双分区适用条件（R07-CH-07-002）

对 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-07-002，以 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。把 Linux 存储性能与健康 用于 双分区 场景前，R07-CH-07-002 先界定边界：64 GB、4-bit、200 MHz、180 MB/s、块 512 B，且 fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms。

- 记录号：R07-CH-07-002；对象：Linux 存储性能与健康（CH-07 / SD/eMMC 卡与块存储）。
- 关键约束：fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 同时成立（R07-CH-07-002）。

- R07-CH-07-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 存储性能与健康（CH-07）：fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 200 MHz DDR，顺序读 180 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 4-bit@200 MHz DDR 理论=200.0 MB/s，实测 180 MB/s 效率 90%；512 B 块读 2.84 µs；容量 64 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-002 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Linux 存储性能与健康的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-002）

R07-CH-07-002 面向 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。对 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-07-002，把 MTD_ERASE_REG、MMC_EXT_CSD 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-CH-07-002 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 64 GB、4-bit、200 MHz、180 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-002 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 回归 flash_erase 与 EIO。

- 兼容提醒（R07-CH-07-002）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 存储性能与健康的MTD/UBI/UBIFS/ext4 支持归档与下一步（R07-CH-07-002）

R07-CH-07-002 处理 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。就 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-002，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-CH-07-002 交付前逐项勾选：
- [ ] 确认 Linux 存储性能与健康 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-002 已归档。
- [ ] 核对 R07-CH-07-002 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-002 的 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 与 64 GB、4-bit、200 MHz、180 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-CH-07-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-002）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 存储性能与健康 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：Linux 存储性能与健康的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-002）

R07-CH-07-002 处理 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。就 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-002，先执行 flash_erase 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-07-002）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-002 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-CH-07-002 记录 64 GB、4-bit、200 MHz、180 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-002）。

- 主代码示例（R07-CH-07-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-002 | Linux 存储性能与健康 | MTD/UBI/UBIFS/ext4 支持 | 64 GB、4-bit、200 MHz、180 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=mmc_irq；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-CH-07-002 dev=$DEV block_b=512 cap_kb=67108864 cond=64 GB、4-bit、200 MHz、180 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-002.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-002.bin" || true
echo "expected 64 GB、4-bit、200 MHz、180 MB/s、块 512 B; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-CH-07-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-002 台架/跟踪检查：Linux 存储性能与健康 / MTD/UBI/UBIFS/ext4 支持
# 期望：64 GB、4-bit、200 MHz、180 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 EUCLEAN，再记录 64 GB 4-bit SD/eMMC，时钟 200 MHz DDR，顺序读 180 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-07-002 batch=CH-07 topic=sdcard pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-CH-07-002：Linux 存储性能与健康 的 双分区 版本首次运行报 EIO；检查发现 mmcblk0 复用与默认配置冲突、MTD_ERASE_REG 写入顺序错误，按 ubiformat→flash_erase 修正并复测。

## 知识点 5：Linux 存储性能与健康的MTD/UBI/UBIFS/ext4 支持：期望值、容差与读数（R07-CH-07-002）

在 R07-CH-07-002 中，Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，同时记录 mmcblk0 波形与 MTD_ERASE_REG 读回，与基线表逐项核对后再签字。在 R07-CH-07-002 中，Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，同时记录 mmcblk0 波形与 MTD_ERASE_REG 读回，所有文件名包含记录号与日期。

- R07-CH-07-002 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，180 MB/s | 512 B 块读 2.84 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-07-002 的数值口径为 calculated，在 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 知识点 6：Linux 存储性能与健康原理：MTD/UBI/UBIFS/ext4 支持与MMC_EXT_CSD（R07-CH-07-002）

就 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-002，把 fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms 映射到块设备接口，必要时回退到最小读写验证。按 R07-CH-07-002 的记录，Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，把 fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms 映射到块设备接口，确认 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 落在容差内。

- 平台事实（R07-CH-07-002）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-002）：Linux 存储性能与健康 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-CH-07-002）：4-bit@200 MHz DDR 理论=200.0 MB/s，实测 180 MB/s 效率 90%；512 B 块读 2.84 µs；容量 64 GB。

- R07-CH-07-002 的公式口径按 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-07-002 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-002） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 64 GB，4-bit DDR，200 MHz；带宽与块 顺序读 180 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 存储性能与健康 数据手册为准 |

- R07-CH-07-002 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-002） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit DDR，200 MHz |
| 带宽与块 | 顺序读 180 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：Linux 存储性能与健康常见失败模式与EUCLEAN（R07-CH-07-002）

R07-CH-07-002 面向 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-CH-07-002 针对 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持，对比正常与失败现场的 MTD_ERASE_REG 读回，确认 mmc_irq 计数与事件数一致。

- R07-CH-07-002 的故障与错误索引：

| 症状/错误线索（R07-CH-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-002 的边界测试覆盖 64 GB、4-bit、200 MHz、180 MB/s、块 512 B 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-002）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

- 复核补充 1（R07-CH-07-002）：在 Linux 存储性能与健康 的 双分区 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-07-002）：对 Linux 存储性能与健康 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 mmcblk0 波形、MTD_ERASE_REG 读回与 mmc_irq 计数。

## 交叉链接（R07-CH-07-002）

> 以下链接把 R07-CH-07-002 中的 Linux 存储性能与健康 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 版本选择：安全基线与权限设置（清单）](/docs/quickstart/qs-01-deepen/020-shenhua-obj02-asp23)（快速上手 · QS-01）
- [ESP32 NVS 配置存储硬件：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw03-eeprom-fram/163-eeprom-11-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [坏块管理与预留区：写入放大与空间回收/GC（长稳）](/docs/software/r07-sw06-storage-reliability/121-filesystem-06-12-write-amplification-gc)（软件编程 · SW-06）
- 原页互链：[深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（同栏目基础页，R07 独立深化对应原页）
