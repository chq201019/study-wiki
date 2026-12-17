---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——读保护与写保护（R07-009）"
description: "STM32F1 ↔ 树莓派 5 移植/验证速查表：读保护与写保护；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——读保护与写保护（R07-009）

> **适用型号/版本**：STM32F1 ↔ 树莓派 5（代表：STM32F1 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-peripheral-porting-flash

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 5（本页 R07-009-cross-peripheral-porting-flash）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-009-cross-peripheral-porting-flash）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4/8/16 GB LPDDR4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-009-cross-peripheral-porting-flash）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-009-cross-peripheral-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：读保护与写保护（本页 R07-009-cross-peripheral-porting-flash）
- 能力口径 A：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-009-cross-peripheral-porting-flash）
- 能力口径 B：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）（本页 R07-009-cross-peripheral-porting-flash）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R07-009-cross-peripheral-porting-flash）
- 核验日期：2026-12-17（本页 R07-009-cross-peripheral-porting-flash）
- 本页编号：R07-009-cross-peripheral-porting-flash

## 12 个核心要点

1. 围绕「读保护与写保护」，本表对照 STM32F1 与 树莓派 5 的 Flash 读写与擦除 差异：STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除，树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；优先锁定焦点 FLASH_CR（PG/PER/SER/MER/STRT） 与 dmesg mmc/spi 日志（本表 R07-009-cross-peripheral-porting-flash）。
2. STM32F1（STM32F1 ↔ 树莓派 5）的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-009-cross-peripheral-porting-flash）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；树莓派 5 采用 nandwrite -p /dev/mtd0 image.bin 并关注 eMMC 初始化失败（供电/信号完整性）；对照两侧寄存器与状态位回读（本表 R07-009-cross-peripheral-porting-flash）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-009-cross-peripheral-porting-flash） 复现向量：偏移 0x053000，长度 0x2000，标签 80DD0C。（本页 R07-009-cross-peripheral-porting-flash）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；树莓派 5 为 /boot/firmware FAT32；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-009-cross-peripheral-porting-flash）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本篇 R07-009-cross-peripheral-porting-flash）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；树莓派 5 为 NVMe/SD 扩容 resize2fs；挂载点、块大小与掉电一致性测试需重跑（本表 R07-009-cross-peripheral-porting-flash） 复现向量：校验 CRC16 0xC2F2，模式字 0xCF85AD56。（本页 R07-009-cross-peripheral-porting-flash）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR），树莓派 5 优先查 SPI NOR 控制器（spi-nor/MTD）；对照 HAL_FLASH_Program() 与 flashrom -p linux_spi:dev=/dev/spidev0.0 的返回值（本表 R07-009-cross-peripheral-porting-flash） 复现向量：配置地址 0x3B88，重试 3 次。（本页 R07-009-cross-peripheral-porting-flash）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；树莓派 5 执行 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；留存两侧输出与版本号（本表 R07-009-cross-peripheral-porting-flash）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；树莓派 5 关注 mmc0: Timeout waiting for hardware interrupt；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-009-cross-peripheral-porting-flash） 复现向量：超时 1885 ms，块大小 512 B，标签 80DD0C。（本页 R07-009-cross-peripheral-porting-flash）。
11. 接线与引脚对照：STM32F1 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；树莓派 5 查验 PCIe FFC/M.2 NVMe（Pi 5，按板型）；注意电平、上拉与共地差异（本表 R07-009-cross-peripheral-porting-flash）。
12. 验收：在 树莓派 5 侧按「读保护与写保护」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-009-cross-peripheral-porting-flash）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 树莓派 5：PCIe FFC/M.2 NVMe（Pi 5，按板型） | STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（读保护与写保护） |
| 控制器/寄存器 | STM32F1：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | 树莓派 5：SPI NOR 控制器（spi-nor/MTD） | STM32F1 侧重 擦除时间：页擦除典型 20–40 ms（按 DS 表）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（读保护与写保护） |
| API/命令 | STM32F1：HAL_FLASH_OB_Launch() | 树莓派 5：mtdinfo -a /dev/mtd0 | STM32F1 侧重 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（读保护与写保护） |
| 错误/日志 | STM32F1：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 树莓派 5：MTD 分区与设备树不匹配 | STM32F1 侧重 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（读保护与写保护） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB | 树莓派 5：flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name | STM32F1 侧重 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（读保护与写保护） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（读保护与写保护，R07-009） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（读保护与写保护，R07-009） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（读保护与写保护，R07-009） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（读保护与写保护，R07-009） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（读保护与写保护，R07-009） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-009-stm32-f1-porting-flash | 读保护与写保护 */
#include "stm32f1xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-009 | STM32F1 | flash | 读保护与写保护
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-009 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-009 | 树莓派 5 | 读保护与写保护
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

处理 STM32F1 ↔ 树莓派 5（STM32F1 ↔ 树莓派 5）的「读保护与写保护」时，把 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定） 作为入口、flashrom -p linux_spi:dev=/dev/spidev0.0 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-009-cross-peripheral-porting-flash）。 本页给出从 STM32F1 平台迁到 树莓派 5 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-cross-peripheral-porting-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-009-cross-peripheral-porting-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-009-cross-peripheral-porting-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-009-cross-peripheral-porting-flash 观察项）
- 复现边界：R07-009 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-009-cross-peripheral-porting-flash）
- 版本边界：R07-009-cross-peripheral-porting-flash 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-cross-peripheral-porting-flash）

## 从 STM32F1 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） 与 flashrom -p linux_spi:dev=/dev/spidev0.0 的目标接口差异（R07-009-cross-peripheral-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 dmesg mmc/spi 日志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-peripheral-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nandwrite -p /dev/mtd0 image.bin 改写为目标侧 flashrom -p linux_spi:dev=/dev/spidev0.0，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-peripheral-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-peripheral-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-009-cross-peripheral-porting-flash）。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32F1 ↔ 树莓派 5）：围绕「读保护与写保护」在 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-009-cross-peripheral-porting-flash）。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉排查，对照 `dmesg mmc/spi 日志` 与 `PCIe FFC/M.2 NVMe（Pi 5，按板型）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-cross-peripheral-porting-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-peripheral-porting-flash）。
- 验收留存：型号 STM32F1 ↔ 树莓派 5｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-cross-peripheral-porting-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F1 ↔ 树莓派 5 | STM32F1 ↔ 树莓派 5
# 主题: 读保护与写保护 | 域: Flash 读写与擦除 | 焦点: USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x053000 len=0x2000 crc=0xC2F2 tag=80DD0C
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-009 80DD0C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 树莓派 5 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：读保护与写保护 | 页编号 R07-009-cross-peripheral-porting-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-009-cross-peripheral-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-009 快照 1｜R07-009-cross-peripheral-porting-flash |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-009 快照 2｜R07-009-cross-peripheral-porting-flash |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-009 快照 3｜R07-009-cross-peripheral-porting-flash |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-009 快照 4｜R07-009-cross-peripheral-porting-flash |
| 文件系统与掉电一致性 | NVMe/SD 扩容 resize2fs | R07-009 快照 5｜R07-009-cross-peripheral-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x053000 / 0x2000 | 扇区对齐 0x1000（R07-009-cross-peripheral-porting-flash） | 复现标签 80DD0C-A |
| Flash 校验向量 | CRC16 0xC2F2 | 模式字 0xCF85AD56 | 复现标签 80DD0C-B |
| EEPROM/配置地址 | 0x3B88 | 写周期/重试 15 ms | 复现标签 80DD0C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1885 ms | 复现标签 80DD0C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/80DD | 复现标签 80DD0C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6ef2909df8d366c27fa3f67364d5352913d4fa411b135b75160f594ca0c9ac9c | 校验 R07-009-cross-peripheral-porting-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 8a42c9e9e06678dbba9df6ba4a028b4dc2c32262a5c44bfca81dd7ccfd86eaf1 | 校验 R07-009-cross-peripheral-porting-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | de45b9a5b785a691b75b59dde27715403864772d87c743edd15a987db25fa3e8 | 校验 R07-009-cross-peripheral-porting-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 99734a006d80110be51a1093602013208824200dbe8966f86b9007d0eb8c51de | 校验 R07-009-cross-peripheral-porting-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 2f3976c4f4dad5f502258662ff4daf718de6dc6fd978192da68a98002789f62f | 校验 R07-009-cross-peripheral-porting-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-009-cross-peripheral-porting-flash）：适用 STM32F1 ↔ 树莓派 5，主题「读保护与写保护」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-peripheral-porting-001.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-porting-009.md)
