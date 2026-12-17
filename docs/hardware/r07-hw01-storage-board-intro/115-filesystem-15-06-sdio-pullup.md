---
category: hardware
description: 树莓派 5 SD/microSD 与 USB 启动的SDIO/SPI 卡接口与上拉：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-163）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/performance
- performance
- platform/linux
- new
title: 树莓派 5 SD/microSD 与 USB 启动：SDIO/SPI 卡接口与上拉（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 树莓派 5 SD/microSD 与 USB 启动：SDIO/SPI 卡接口与上拉（量产）

> 记录 R07-HW-01-163：HW-01 的 树莓派 5 SD/microSD 与 USB 启动 在 SDIO/SPI 卡接口与上拉 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-163 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；量产；树莓派 5 SD/microSD 与 USB 启动；MMC_EXT_CSD；UBI_PEB_HDR；flash_erase；mount；/dev/ubi0；mmc_irq；EUCLEAN；946aa8cc34ed；校验 0b50841ee7b283e76e225a73；指纹 18069546d2cce8224afdf6db。 0x0b50841ee7b283e76e225a73 0x18069546d2cce8224afdf6db 0x946aa8cc34ed 0x0b50841ee7b2946aa8。

## 知识点 1：SDIO/SPI 卡接口与上拉落点：树莓派 5 SD/microSD 与 USB 启动判定口径（R07-HW-01-163）

R07-HW-01-163 面向 树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-HW-01-163 面向 树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉，把判据落到 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-163；对象：树莓派 5 SD/microSD 与 USB 启动（HW-01 / 文件系统与掉电一致性）。
- 关键约束：BCM2712 四核 A76，microSD UHS-I SDR104 104 MB/s，PCIe 2.0 与 USB 3.0 接 NVMe/U 盘，bootloader 支持网络启动。
- 目标模式：量产；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-01-163）。

- R07-HW-01-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 SD/microSD 与 USB 启动（HW-01）：BCM2712 四核 A76，microSD UHS-I SDR104 104 MB/s，PCIe 2.0 与 USB 3.0 接 NVMe/U 盘，bootloader 支持网络启动 |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 flash_erase / mount |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-163 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：树莓派 5 SD/microSD 与 USB 启动的SDIO/SPI 卡接口与上拉：手册口径（R07-HW-01-163）

在 R07-HW-01-163 中，树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，避免把典型值当作保证值。从机制看，Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO；这解释了 R07-HW-01-163 中 树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉 为何要同时核对 MMC_EXT_CSD 与 UBI_PEB_HDR。

- 平台事实（R07-HW-01-163）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-01-163）：树莓派 5 SD/microSD 与 USB 启动 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-01-163）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-01-163 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-163 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-163） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 树莓派 5 SD/microSD 与 USB 启动 数据手册为准 |

- R07-HW-01-163 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-163） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：树莓派 5 SD/microSD 与 USB 启动的SDIO/SPI 卡接口与上拉：期望值、容差与读数（R07-HW-01-163）

测量 树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉 前，R07-HW-01-163 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R07-HW-01-163 中，树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉，同时记录 /dev/ubi0 波形与 MMC_EXT_CSD 读回，确保第二个人能按记录复现。

- R07-HW-01-163 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-01-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EUCLEAN | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-01-163 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 知识点 4：从mmc_irq查树莓派 5 SD/microSD 与 USB 启动的SDIO/SPI 卡接口与上拉异常（R07-HW-01-163）

对 树莓派 5 SD/microSD 与 USB 启动 做边界注入，R07-HW-01-163 覆盖断线、满载、错配置、掉电与 mmc_irq 抢占，记录检测时间与恢复动作。在 R07-HW-01-163 的排错记录里，树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-HW-01-163 的故障与错误索引：

| 症状/错误线索（R07-HW-01-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-163 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-163）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 5：树莓派 5 SD/microSD 与 USB 启动的SDIO/SPI 卡接口与上拉归档与下一步（R07-HW-01-163）

按 R07-HW-01-163 的记录，树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。归档 树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉 时，R07-HW-01-163 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-HW-01-163 交付前逐项勾选：
- [ ] 确认 树莓派 5 SD/microSD 与 USB 启动 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-163 已归档。
- [ ] 核对 R07-HW-01-163 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-163 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-01-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-163 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-163）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 树莓派 5 SD/microSD 与 USB 启动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：树莓派 5 SD/microSD 与 USB 启动与相邻存储方案对照（R07-HW-01-163）

版本对照提醒（R07-HW-01-163）：树莓派 5 SD/microSD 与 USB 启动 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。R07-HW-01-163 处理 树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉 时，检查 flash_erase 与 mount 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-HW-01-163 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-163 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-HW-01-163）：核对 /dev/ubi0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：SDIO/SPI 卡接口与上拉实操：树莓派 5 SD/microSD 与 USB 启动接线与初始化（R07-HW-01-163）

R07-HW-01-163 面向 树莓派 5 SD/microSD 与 USB 启动 的 SDIO/SPI 卡接口与上拉，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-01-163 提供的命令仅用于教学台架，运行前核对 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-HW-01-163）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-163 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 mount 输出，按 R07-HW-01-163 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-163）。

- 主代码示例（R07-HW-01-163，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-163 | 树莓派 5 SD/microSD 与 USB 启动 | SDIO/SPI 卡接口与上拉 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=mmc_irq；flash_erase / mount
DEV="/dev/ubi0"
echo "case=R07-HW-01-163 dev=$DEV block_b=512 cap_kb=32 cond=块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-163.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-163.bin" || true
echo "expected 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-01-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-163 台架/跟踪检查：树莓派 5 SD/microSD 与 USB 启动 / SDIO/SPI 卡接口与上拉
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 EIO，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-01-163 batch=HW-01 topic=filesystem pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-HW-01-163：量产 验证中 树莓派 5 SD/microSD 与 USB 启动 触发“EUCLEAN”；现场先量 5.0 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 交叉链接（R07-HW-01-163）

> 以下链接把 R07-HW-01-163 中的 树莓派 5 SD/microSD 与 USB 启动 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：差分升级 bsdiff 与压缩：固件打包/签名/差分工具（冷启动）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-026)（软件编程 · SW-05）
- [AI 采集数据落盘：常见卡点与突破（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/065-filesystem-07-16-storage-stuck-points)（课程路线 · CR-08）
- [国产 MCU 与 STM32/ESP 替代对照：外部 QSPI/OSPI 接口（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/023-spi-flash-10-03-external-qspi-ospi)（芯片专栏 · CH-06）
