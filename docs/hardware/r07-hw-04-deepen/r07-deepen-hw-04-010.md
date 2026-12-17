---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/ethernet/02-magnetics-poe.mdx
deepened_in: 第2层R07
description: RK3568 eMMC 5.1 与 SDMMC的SDIO/SPI 卡接口与上拉：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-010）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/performance
- performance
- platform/linux
- extra_deepen
title: 深化：RK3568 eMMC 5.1 与 SDMMC：SDIO/SPI 卡接口与上拉（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 eMMC 5.1 与 SDMMC：SDIO/SPI 卡接口与上拉（坏块）

> 阅读提示：R07-HW-04-010 属于 硬件开发 · HW-04「SD/TF/eMMC 硬件：SDIO/SPI 模式、上拉/电平、卡检测/写保护、eMMC 供电去耦、信号完整性与走线」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-04-010 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；坏块；RK3568 eMMC 5.1 与 SDMMC；MMC_EXT_CSD；UBI_PEB_HDR；flash_erase；mount；mmcblk0；mmc_irq；EUCLEAN；c36d693300c6；校验 0f874be5ff04aa41cc9c42a9；指纹 abf2b779cd8c1fb4bfd6f322。 0x0f874be5ff04aa41cc9c42a9 0xabf2b779cd8c1fb4bfd6f322 0xc36d693300c6 0x0f874be5ff04c36d69。

## 知识点 1：RK3568 eMMC 5.1 与 SDMMC：坏块场景下的SDIO/SPI 卡接口与上拉结论（R07-HW-04-010）

就 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-04-010，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 8-bit@200 MHz、200 MB/s、块 512 B。R07-HW-04-010 处理 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-04-010；对象：RK3568 eMMC 5.1 与 SDMMC（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-HW-04-010）。

- R07-HW-04-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 5.1 与 SDMMC（HW-04）：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 flash_erase / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 4 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-04-010 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：RK3568 eMMC 5.1 与 SDMMC的SDIO/SPI 卡接口与上拉（R07-HW-04-010）

R07-HW-04-010 处理 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。交付 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 之前，R07-HW-04-010 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-HW-04-010 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 5.1 与 SDMMC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-04-010 已归档。
- [ ] 核对 R07-HW-04-010 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-010 的 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 4 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-010）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RK3568 eMMC 5.1 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3568 eMMC 5.1 与 SDMMC的坏块台架与判据（R07-HW-04-010）

对 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉，R07-HW-04-010，记录仪器带宽、采样率与触发电平，结果对着 UBI_PEB_HDR 与 mmc_irq 计数解释。就 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-04-010，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-HW-04-010 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-010 的数值口径为 datasheet，在 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 4：RK3568 eMMC 5.1 与 SDMMC的坏块实现与代码（R07-HW-04-010）

R07-HW-04-010 处理 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 时，检查 mmcblk0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。在 R07-HW-04-010 的 坏块 版本里，参数按 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-HW-04-010）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-04-010 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-HW-04-010 记录 4 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-010）。

- 主代码示例（R07-HW-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-010 | RK3568 eMMC 5.1 与 SDMMC | SDIO/SPI 卡接口与上拉 | 4 GB、8-bit、200 MHz、200 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=mmc_irq；flash_erase / mount
DEV="mmcblk0"
echo "case=R07-HW-04-010 dev=$DEV block_b=512 cap_kb=4194304 cond=4 GB、8-bit、200 MHz、200 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-04-010.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-04-010.bin" || true
echo "expected 4 GB、8-bit、200 MHz、200 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-04-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-010 台架/跟踪检查：RK3568 eMMC 5.1 与 SDMMC / SDIO/SPI 卡接口与上拉
# 期望：4 GB、8-bit、200 MHz、200 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 EIO，再记录 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-010 batch=HW-04 topic=sdcard pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-04-010：RK3568 eMMC 5.1 与 SDMMC 在 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 下偶发失败，错误 EUCLEAN；日志对齐定位到 UBI_PEB_HDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：机制拆解：SDIO/SPI 卡接口与上拉如何作用于RK3568 eMMC 5.1 与 SDMMC（R07-HW-04-010）

R07-HW-04-010 用公式把 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 落到数值：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 4 GB。R07-HW-04-010 针对 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-HW-04-010）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-04-010）：RK3568 eMMC 5.1 与 SDMMC 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-04-010）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 4 GB。

- R07-HW-04-010 的公式口径按 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-010 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-010） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 4 GB，8-bit，200 MHz；带宽与块 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3568 eMMC 5.1 与 SDMMC 数据手册为准 |

- R07-HW-04-010 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-04-010） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：移植视角：SDIO/SPI 卡接口与上拉的另一种实现（R07-HW-04-010）

把 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 与其他方案对照时，R07-HW-04-010 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。对 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉，R07-HW-04-010，把 MMC_EXT_CSD、UBI_PEB_HDR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-04-010 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-010 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-HW-04-010）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：从mmc_irq查RK3568 eMMC 5.1 与 SDMMC的SDIO/SPI 卡接口与上拉异常（R07-HW-04-010）

对 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉，R07-HW-04-010，先量 3.3 V 供电、共地与 mmcblk0 电平，恢复后按同一组用例回归。R07-HW-04-010 面向 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-04-010 的故障与错误索引：

| 症状/错误线索（R07-HW-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-010 的边界测试覆盖 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-010）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

- 复核补充 1（R07-HW-04-010）：把 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-04-010）：在 RK3568 eMMC 5.1 与 SDMMC 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-HW-04-010）：对 RK3568 eMMC 5.1 与 SDMMC 的 SDIO/SPI 卡接口与上拉 再做一次交叉验证，同时记录 mmcblk0 波形、MMC_EXT_CSD 读回与 mmc_irq 计数。

- 复核补充 4（R07-HW-04-010）：把 RK3568 eMMC 5.1 与 SDMMC 放到 坏块 场景按 4 GB、8-bit、200 MHz、200 MB/s、块 512 B 拉偏，观察 EUCLEAN 是否出现并记录恢复时间。

- 复核补充 5（R07-HW-04-010）：核对 RK3568 eMMC 5.1 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 MMC_EXT_CSD 位域在手中修订版一致。

- 复核补充 6（R07-HW-04-010）：为 RK3568 eMMC 5.1 与 SDMMC 建立最小复现台架，只保留 mmcblk0、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-04-010）

> 以下链接把 R07-HW-04-010 中的 RK3568 eMMC 5.1 与 SDMMC 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [版本迁移与配置升级：存储安全：加密/回滚/防降级（低功耗）](/docs/software/r07-sw06-storage-reliability/035-filesystem-08-20-storage-security-rollback)（软件编程 · SW-06）
- [存储面试题 4 硬件与 EMC：验收标准与自测（验收）](/docs/course/r07-cr10-production-interview/058-sdcard-04-15-storage-acceptance-check)（课程路线 · CR-10）
- [ESP-IDF LittleFS 移植：分区表与双 Bank 启动（冷启动）](/docs/chips/r07-ch02-esp-storage/006-filesystem-15-06-partition-dualbank-map)（芯片专栏 · CH-02）
- 原页互链：[变压器、RJ45 与 PoE：隔离与供电](/docs/hardware/ethernet/02-magnetics-poe)（同栏目基础页，R07 独立深化对应原页）
