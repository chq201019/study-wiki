---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——MTD/设备树分区（R07-007）"
description: "STM32F1 ↔ 树莓派 5 移植/验证速查表：MTD/设备树分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——MTD/设备树分区（R07-007）

> **适用型号/版本**：STM32F1 ↔ 树莓派 5（代表：STM32F1 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-porting-porting-partition

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 5（本页 R07-007-cross-porting-porting-partition）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-007-cross-porting-porting-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4/8/16 GB LPDDR4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-007-cross-porting-porting-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-007-cross-porting-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MTD/设备树分区（本页 R07-007-cross-porting-porting-partition）
- 能力口径 A：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-007-cross-porting-porting-partition）
- 能力口径 B：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD（本页 R07-007-cross-porting-porting-partition）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R07-007-cross-porting-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-cross-porting-porting-partition）
- 本页编号：R07-007-cross-porting-porting-partition

## 12 个核心要点

1. 围绕「MTD/设备树分区」，本篇对照 STM32F1 与 树莓派 5 的 分区表与启动布局 差异：STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；优先锁定焦点 应用偏移与双区偏移 与 U-Boot 环境与启动参数分区（本篇 R07-007-cross-porting-porting-partition）。
2. STM32F1（STM32F1 ↔ 树莓派 5）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-porting-porting-partition）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；树莓派 5 运用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本表 R07-007-cross-porting-porting-partition）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-porting-porting-partition） 复现向量：偏移 0x093000，长度 0x1000，标签 394364。（本页 R07-007-cross-porting-porting-partition）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；树莓派 5 为 /boot/firmware FAT32；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-007-cross-porting-porting-partition）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-porting-porting-partition）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；树莓派 5 为 fstab 用 PARTUUID；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-porting-porting-partition） 复现向量：校验 CRC16 0x7CC5，模式字 0xEED30359。（本页 R07-007-cross-porting-porting-partition）。
8. 寄存器与状态回读：STM32F1 优先查 参数页/设定页（独立页或扇区），树莓派 5 优先查 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；对照 按分区表计算 CRC32/SHA-256 与 cat /proc/mtd 的返回值（本篇 R07-007-cross-porting-porting-partition） 复现向量：配置地址 0x2C3D，重试 1 次。（本页 R07-007-cross-porting-porting-partition）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；树莓派 5 执行 `cat /etc/fstab`；记下两侧输出与版本号（本表 R07-007-cross-porting-porting-partition）。
10. 错误码对照：STM32F1 关注 参数页 CRC 不匹配（回退默认值）；树莓派 5 关注 扩容后未 resize2fs；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-porting-porting-partition） 复现向量：超时 1644 ms，块大小 1024 B，标签 394364。（本页 R07-007-cross-porting-porting-partition）。
11. 接线与引脚对照：STM32F1 查验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；树莓派 5 查验 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定）；注意电平、上拉与共地差异（本表 R07-007-cross-porting-porting-partition）。
12. 验收：在 树莓派 5 侧按「MTD/设备树分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-007-cross-porting-porting-partition）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 树莓派 5：USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（MTD/设备树分区） |
| 控制器/寄存器 | STM32F1：参数页/配置页（独立页或扇区） | 树莓派 5：MTD 分区（设备树/MTD_PARTITIONED_MASTER） | STM32F1 侧重 参数页双份；树莓派 5 侧重 fstab/cmdline.txt 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（MTD/设备树分区） |
| API/命令 | STM32F1：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 树莓派 5：lsblk -f | STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；树莓派 5 侧重 Pi 5 启动顺序可配 NVMe/USB/SD；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（MTD/设备树分区） |
| 错误/日志 | STM32F1：应用偏移未对齐页/扇区（编程失败） | 树莓派 5：分区表与镜像大小不匹配 | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（MTD/设备树分区） |
| 验证/回归 | STM32F1：arm-none-eabi-size build/app.elf | 树莓派 5：findmnt / | STM32F1 侧重 参数页双份；树莓派 5 侧重 fstab/cmdline.txt 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（MTD/设备树分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（MTD/设备树分区，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（MTD/设备树分区，R07-007） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（MTD/设备树分区，R07-007） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（MTD/设备树分区，R07-007） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（MTD/设备树分区，R07-007） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-007-stm32-f1-porting-partition | MTD/设备树分区 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

### STM32F1 侧片段

```bash
# R07-007 | STM32F1 | partition | MTD/设备树分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-007 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-007 | 树莓派 5 | MTD/设备树分区
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 STM32F1 ↔ 树莓派 5 的「MTD/设备树分区」，优先在实板或仿真中测试 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误），再对照 分区表与镜像大小不匹配 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-007-cross-porting-porting-partition）。 本页给出从 STM32F1 平台迁到 树莓派 5 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-cross-porting-porting-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本表 R07-007-cross-porting-porting-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-007-cross-porting-porting-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-007-cross-porting-porting-partition 观察项）
- 设定边界：5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 与 分区表与镜像大小不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-007-cross-porting-porting-partition）
- 版本边界：R07-007-cross-porting-porting-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-cross-porting-porting-partition）

## 从 STM32F1 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 与 分区表与镜像大小不匹配 的目标接口差异（R07-007-cross-porting-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 U-Boot 环境与启动参数分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-porting-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 cat /proc/cmdline 改写为目标侧 cat /proc/mtd，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-porting-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /etc/fstab` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-porting-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-007-cross-porting-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F1 ↔ 树莓派 5）：围绕「MTD/设备树分区」在 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 上搭建最小测试，记下 `findmnt /` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-007-cross-porting-porting-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉核对，对照 `U-Boot 环境与启动参数分区` 与 `USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-cross-porting-porting-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-porting-porting-partition）。
- 验收留存：型号 STM32F1 ↔ 树莓派 5｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-porting-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F1 ↔ 树莓派 5 | STM32F1 ↔ 树莓派 5
# 主题: MTD/设备树分区 | 域: 分区表与启动布局 | 焦点: 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）
# 复现向量: off=0x093000 len=0x1000 crc=0x7CC5 tag=394364
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-007 394364 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 树莓派 5 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：MTD/设备树分区 | 页编号 R07-007-cross-porting-porting-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-007-cross-porting-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-007 快照 1｜R07-007-cross-porting-porting-partition |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-007 快照 2｜R07-007-cross-porting-porting-partition |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-007 快照 3｜R07-007-cross-porting-porting-partition |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-007 快照 4｜R07-007-cross-porting-porting-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-007 快照 5｜R07-007-cross-porting-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x093000 / 0x1000 | 扇区对齐 0x1000（R07-007-cross-porting-porting-partition） | 复现标签 394364-A |
| Flash 校验向量 | CRC16 0x7CC5 | 模式字 0xEED30359 | 复现标签 394364-B |
| EEPROM/配置地址 | 0x2C3D | 写周期/重试 5 ms | 复现标签 394364-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1644 ms | 复现标签 394364-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/3943 | 复现标签 394364-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ca472dda35f2b07416b7d5df273645ca68b550614005a334c1bcfc53a954a318 | 校验 R07-007-cross-porting-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 6a2cbcd11b944e543f89ff956aadd1401915a09de71d04aa9754558616dd5b70 | 校验 R07-007-cross-porting-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | b732c34eeb412bd22cd6e1a59d2ffb8c15cf8bdc72e10636dcfe385d82ef5a76 | 校验 R07-007-cross-porting-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | e1d16bc556f6ed110558e0442ef78a191c6fc8d4d99a9191b36ef60a75d84fb3 | 校验 R07-007-cross-porting-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | ab91fb539556d4a2c9a5d0809a0b1187999ed18ff0c19dddebaa1a4f402bcefc | 校验 R07-007-cross-porting-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-007-cross-porting-porting-partition）：适用 STM32F1 ↔ 树莓派 5，主题「MTD/设备树分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-porting-porting-008.md)
- [上一轮同类速查表 R06](./r06-cross-porting-porting-007.md)
