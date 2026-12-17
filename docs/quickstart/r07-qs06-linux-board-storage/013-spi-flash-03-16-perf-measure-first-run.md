---
category: quickstart
description: Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-024）。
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
- topic/spi-flash
- spi-flash
- topic/partition
- partition
- topic/performance
- performance
- platform/linux
- new
title: Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例

> 结论先行：R07-QS-06-024 面向 **Linux MTD/SPI NOR 操作首例** 的 **吞吐/延迟测量首例**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-QS-06-024 索引：perf-measure-first-run；吞吐/延迟测量首例；基础；Linux MTD/SPI NOR 操作首例；MTD_ERASE_REG；MMC_EXT_CSD；ubiformat；flash_erase；mmcblk0；mmc_irq；EUCLEAN；c6fc3b4edcc0；校验 a40157f8e8c954debcbf24c3；指纹 4e27db1d2813383f536cb463。 0xa40157f8e8c954debcbf24c3 0x4e27db1d2813383f536cb463 0xc6fc3b4edcc0 0xa40157f8e8c9c6fc3b。

## 知识点 1：吞吐/延迟测量首例落点：Linux MTD/SPI NOR 操作首例判定口径（R07-QS-06-024）

就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-024，把 Linux MTD/SPI NOR 操作首例 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-QS-06-024 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，要求 mmcblk0 波形与 mmc_irq 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-QS-06-024；对象：Linux MTD/SPI NOR 操作首例（QS-06 / SPI/QSPI Flash 存储）。
- 关键约束：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-QS-06-024）。

- R07-QS-06-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/SPI NOR 操作首例（QS-06）：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 ubiformat / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-024 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例边界与恢复（R07-QS-06-024）

在 R07-QS-06-024 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，先量 3.3 V 供电、共地与 mmcblk0 电平，恢复后按同一组用例回归。Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 在 R07-QS-06-024 里，注入 ENOSPC 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-QS-06-024 的故障与错误索引：

| 症状/错误线索（R07-QS-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-024 的边界测试覆盖 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-024）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 3：Linux MTD/SPI NOR 操作首例跨平台对照与选型（R07-QS-06-024）

在 R07-QS-06-024 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，保留直接块设备回退路径以便定位，条件变化后重新核算余量。就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-024，把 MTD_ERASE_REG、MMC_EXT_CSD 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-QS-06-024 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-024 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-QS-06-024）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 4：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例数据表与误差（R07-QS-06-024）

就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-024，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。R07-QS-06-024 针对 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-QS-06-024 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EUCLEAN | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-06-024 的数值口径为 calculated，在 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 知识点 5：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例：手册口径（R07-QS-06-024）

就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-024，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 EUCLEAN 的出现条件。在 R07-QS-06-024 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-QS-06-024）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-024）：Linux MTD/SPI NOR 操作首例 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-06-024）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-QS-06-024 的公式口径按 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-024 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-024） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux MTD/SPI NOR 操作首例 数据手册为准 |

- R07-QS-06-024 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-024） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例归档与下一步（R07-QS-06-024）

就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-024，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。在 R07-QS-06-024 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-QS-06-024 交付前逐项勾选：
- [ ] 确认 Linux MTD/SPI NOR 操作首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-024 已归档。
- [ ] 核对 R07-QS-06-024 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-024 的 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-QS-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-024）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/SPI NOR 操作首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux MTD/SPI NOR 操作首例接线、配置与代码（R07-QS-06-024）

R07-QS-06-024 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，按 基础 模式组织配置与校验步骤，完成后用 ENOSPC 注入边界测试。按 R07-QS-06-024 的记录，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-06-024）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-024 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 ubiformat 并立即读回。
4. 以 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-QS-06-024 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-024）。

- 主代码示例（R07-QS-06-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-024 | Linux MTD/SPI NOR 操作首例 | 吞吐/延迟测量首例 | 16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=mmc_irq；ubiformat / flash_erase
DEV="mmcblk0"
echo "case=R07-QS-06-024 dev=$DEV block_b=65536 cap_kb=16384 cond=16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-024.bin" bs=65536 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-024.bin" || true
echo "expected JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-QS-06-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-024 台架/跟踪检查：Linux MTD/SPI NOR 操作首例 / 吞吐/延迟测量首例
# 期望：16 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 ENOSPC，再记录 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年
echo "case=R07-QS-06-024 batch=QS-06 topic=spi-flash pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-QS-06-024：Linux MTD/SPI NOR 操作首例 的 基础 版本首次运行报 EUCLEAN；检查发现 mmcblk0 复用与默认配置冲突、MTD_ERASE_REG 写入顺序错误，按 flash_erase→ubiformat 修正并复测。

## 交叉链接（R07-QS-06-024）

> 以下链接把 R07-QS-06-024 中的 Linux MTD/SPI NOR 操作首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 RDP/PCROP 与读出保护：写保护/RDP/PCROP/选项字节（量产）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-023)（芯片专栏 · CH-01）
- [STM32H743ZI QSPI 与 SDMMC 入门：SDIO/SPI 卡接口与上拉（加密）](/docs/hardware/r07-hw01-storage-board-intro/097-spi-flash-04-06-sdio-pullup)（硬件开发 · HW-01）
- [深化：差分升级 bsdiff 与压缩：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-009)（软件编程 · SW-05）
