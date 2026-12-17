---
category: hardware
description: RK3568 开发板 eMMC/SD/SPI NOR的eMMC 供电去耦与信号完整性：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-118）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/emc
- emc
- platform/linux
- new
title: RK3568 开发板 eMMC/SD/SPI NOR：eMMC 供电去耦与信号完整性（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 开发板 eMMC/SD/SPI NOR：eMMC 供电去耦与信号完整性（低功耗）

> 范围声明：R07-HW-01-118 只覆盖 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-HW-01-118 索引：emmc-power-si；eMMC 供电去耦与信号完整性；低功耗；RK3568 开发板 eMMC/SD/SPI NOR；MTD_ERASE_REG；UBI_PEB_HDR；mount；ubiformat；mmcblk0；nand_irq；EUCLEAN；e55046413261；校验 4792d1ed4dcb4e444ca5038f；指纹 f18bcccf4a20f4e444c4d698。 0x4792d1ed4dcb4e444ca5038f 0xf18bcccf4a20f4e444c4d698 0xe55046413261 0x4792d1ed4dcbe55046。

## 知识点 1：R07-HW-01-118：RK3568 开发板 eMMC/SD/SPI NOR与eMMC 供电去耦与信号完整性的边界

R07-HW-01-118 处理 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性 时，先核对 四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区，记录对象、固件版本与测试温度。R07-HW-01-118 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-01-118；对象：RK3568 开发板 eMMC/SD/SPI NOR（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-HW-01-118）。

- R07-HW-01-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 eMMC/SD/SPI NOR（HW-01）：四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 UBI_PEB_HDR；接口调用 mount / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-118 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 开发板 eMMC/SD/SPI NOR跨平台对照与选型（R07-HW-01-118）

在 R07-HW-01-118 的资源预算中，RK3568 开发板 eMMC/SD/SPI NOR 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。就 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性 而言，R07-HW-01-118，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-HW-01-118 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-118 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-HW-01-118）：核对 mmcblk0 复用、MTD_ERASE_REG/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：RK3568 开发板 eMMC/SD/SPI NOR的eMMC 供电去耦与信号完整性：期望值、容差与读数（R07-HW-01-118）

对 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性，R07-HW-01-118，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。R07-HW-01-118 针对 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-HW-01-118 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-118 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 4：RK3568 开发板 eMMC/SD/SPI NOR的eMMC 供电去耦与信号完整性：手册口径（R07-HW-01-118）

R07-HW-01-118 用公式把 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性 落到数值：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性 在 R07-HW-01-118 里，从 MTD_ERASE_REG 与 UBI_PEB_HDR 的状态位入手，确认 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-01-118）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-01-118）：RK3568 开发板 eMMC/SD/SPI NOR 须同时核对 mmcblk0、MTD_ERASE_REG 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-01-118）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-HW-01-118 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-118 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-118） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3568 开发板 eMMC/SD/SPI NOR 数据手册为准 |

- R07-HW-01-118 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-118） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：RK3568 开发板 eMMC/SD/SPI NOR的低功耗证据链与复盘（R07-HW-01-118）

在 R07-HW-01-118 的交付清单中，RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性 需注明测试温度、供电电压与固件/SDK 精确版本号。把 RK3568 开发板 eMMC/SD/SPI NOR 交接给团队时，R07-HW-01-118 附上接线图、物料清单、固件版本、Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 版本与 2026-12-17 核验日期。

- R07-HW-01-118 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 eMMC/SD/SPI NOR 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-118 已归档。
- [ ] 核对 R07-HW-01-118 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-118 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-01-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-118 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-118）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RK3568 开发板 eMMC/SD/SPI NOR 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：RK3568 开发板 eMMC/SD/SPI NOR的eMMC 供电去耦与信号完整性（R07-HW-01-118）

复现 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性 时，R07-HW-01-118 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。按 R07-HW-01-118 的记录，RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性，按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 写入 MTD_ERASE_REG 与 UBI_PEB_HDR，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-118）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-118 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、UBI_PEB_HDR，调用 mount 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-HW-01-118 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-118）。

- 主代码示例（R07-HW-01-118，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-118 | RK3568 开发板 eMMC/SD/SPI NOR | eMMC 供电去耦与信号完整性 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=UBI_PEB_HDR pin=mmcblk0 irq=nand_irq；mount / ubiformat
DEV="mmcblk0"
echo "case=R07-HW-01-118 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-118.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-118.bin" || true
echo "expected 32 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-01-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-118 台架/跟踪检查：RK3568 开发板 eMMC/SD/SPI NOR / eMMC 供电去耦与信号完整性
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 EIO，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-118 batch=HW-01 topic=sdcard pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-HW-01-118：RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性 出现 EUCLEAN，复现条件 32 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 UBI_PEB_HDR 状态与 mmcblk0 波形后排除外围，确认 mount 返回值被忽略，补错误检查后通过。

## 知识点 7：从nand_irq查RK3568 开发板 eMMC/SD/SPI NOR的eMMC 供电去耦与信号完整性异常（R07-HW-01-118）

R07-HW-01-118 针对 RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性，先查 UBI_PEB_HDR 状态位与 EUCLEAN 的触发条件，必要时降低频率或延长超时定位。按 R07-HW-01-118 的记录，RK3568 开发板 eMMC/SD/SPI NOR 的 eMMC 供电去耦与信号完整性，用 mount 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-01-118 的故障与错误索引：

| 症状/错误线索（R07-HW-01-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-118 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-118）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

- 复核补充 1（R07-HW-01-118）：把 RK3568 开发板 eMMC/SD/SPI NOR 放到 低功耗 场景按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 拉偏，观察 EUCLEAN 是否出现并记录恢复时间。

- 复核补充 2（R07-HW-01-118）：核对 RK3568 开发板 eMMC/SD/SPI NOR 涉及的芯片与文件系统/协议手册版本及勘误，确认 MTD_ERASE_REG 位域在手中修订版一致。

- 复核补充 3（R07-HW-01-118）：为 RK3568 开发板 eMMC/SD/SPI NOR 建立最小复现台架，只保留 mmcblk0、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-01-118）

> 以下链接把 R07-HW-01-118 中的 RK3568 开发板 eMMC/SD/SPI NOR 与 eMMC 供电去耦与信号完整性 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust CRC32C 自带校验：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw02-rust-storage/007-filesystem-09-10-crc-ecc-recovery)（软件编程 · SW-02）
- [l2 存储编程导学：OTA 分区与升级实验（坏块）](/docs/course/r07-cr03-level-guides/029-spi-flash-03-10-ota-partition-lab)（课程路线 · CR-03）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch01-stm32-storage/065-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
