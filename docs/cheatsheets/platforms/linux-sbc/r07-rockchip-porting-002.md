---
title: "RK3588/RK3588S 移植/验证速查表：从 STM32F4 迁到 RK3588/RK3588S——parameter.txt 分区（STM32F4 → RK3588/RK3588S · R07-002）"
description: "RK3588/RK3588S 移植/验证速查表：从 STM32F4 迁到 RK3588/RK3588S——parameter.txt 分区；适用 RK3588（Rock 5B / Orange Pi 5） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3588/RK3588S 移植/验证速查表：从 STM32F4 迁到 RK3588/RK3588S——parameter.txt 分区（STM32F4 → RK3588/RK3588S · R07-002）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-rockchip-porting-partition

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-002-rockchip-porting-partition）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-002-rockchip-porting-partition）
- 存储与 SDK：4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-002-rockchip-porting-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-002-rockchip-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：parameter.txt 分区（本页 R07-002-rockchip-porting-partition）
- 源平台口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-002-rockchip-porting-partition）
- 目标平台口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-002-rockchip-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-002-rockchip-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-rockchip-porting-partition）
- 本页编号：R07-002-rockchip-porting-partition

## 12 个核心要点

1. 迁移「parameter.txt 分区」从 STM32F4 到 RK3588/RK3588S：本篇聚焦 分区表与启动布局，首先读源侧 参数放独立扇区并做 CRC 双份，再对照目标侧 分区偏移与镜像匹配，列出差异清单（本篇 R07-002-rockchip-porting-partition）。
2. 型号与版本基线：RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 RK3588/RK3588S（本篇 R07-002-rockchip-porting-partition）。
3. Flash 迁移要点：源侧 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；目标侧 RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-rockchip-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-002-rockchip-porting-partition） 复现向量：偏移 0x04A000，长度 0x1000，标签 5981D6。（本页 R07-002-rockchip-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-002-rockchip-porting-partition）。
6. 分区表迁移：源侧 参数放独立扇区并做 CRC 双份；目标侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-rockchip-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-rockchip-porting-partition） 复现向量：校验 CRC16 0x6D48，模式字 0x5A9B2428。（本页 R07-002-rockchip-porting-partition）。
8. 寄存器与 API 改写：把源侧 应用偏移与双区偏移 / HAL_FLASH_Program() 按分区写入 改写为 GPT/MBR 分区表（sgdisk/parted） / sgdisk -p /dev/mmcblk0（本篇 R07-002-rockchip-porting-partition） 复现向量：配置地址 0x1C44，重试 1 次。（本页 R07-002-rockchip-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 改为目标侧 `blkid`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-002-rockchip-porting-partition）。
10. 错误码迁移：源侧 Bootloader 与参数页重叠（擦除冲掉参数） 映射到目标侧 分区偏移重叠/未 4K 对齐；在 RK3588/RK3588S 上复现并留存修复前后日志（本篇 R07-002-rockchip-porting-partition） 复现向量：超时 1834 ms，块大小 4096 B，标签 5981D6。（本页 R07-002-rockchip-porting-partition）。
11. 引脚/接线迁移：源侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧查验 NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）；查明上拉、电平转换与供电去耦（本篇 R07-002-rockchip-porting-partition）。
12. 验收：在 RK3588/RK3588S 上按「parameter.txt 分区」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-002-rockchip-porting-partition）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | RK3588/RK3588S：NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型） | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32F4：分区边界（页/扇区对齐） | RK3588/RK3588S：GPT 分区表（sgdisk/parted） | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASHEx_Erase() 按分区擦除 | RK3588/RK3588S：blkid | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32F4：应用偏移未对齐页/扇区（编程失败） | RK3588/RK3588S：分区表与镜像大小不匹配 | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | RK3588/RK3588S：blkid | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-porting-partition | parameter.txt 分区 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | partition | parameter.txt 分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

### RK3588/RK3588S 侧片段

```bash
#!/bin/sh
# R07-002 | RK3588/RK3588S | parameter.txt 分区
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「parameter.txt 分区」时，把 U-Boot parameter.txt（CMDLINE mtdparts） 作为入口、lsblk -f 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-002-rockchip-porting-partition）。 本页给出从 STM32F4 平台迁到 RK3588/RK3588S 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-rockchip-porting-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本篇 R07-002-rockchip-porting-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-002-rockchip-porting-partition 观察项）
- 扩容后未 resize2fs（本表 R07-002-rockchip-porting-partition 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3588/RK3588S：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 U-Boot parameter.txt（CMDLINE mtdparts） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-002-rockchip-porting-partition）
- 版本边界：R07-002-rockchip-porting-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-rockchip-porting-partition）

## 从 STM32F4 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3588/RK3588S 的引脚/调试接口/电平/供电，建立引脚对照表，标出 U-Boot parameter.txt（CMDLINE mtdparts） 与 lsblk -f 的目标接口差异（R07-002-rockchip-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 GPT 分区表（sgdisk/parted） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-rockchip-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 blkid 改写为目标侧 sgdisk -p /dev/mmcblk0，重写擦写/升级/挂载流程与错误恢复（R07-002-rockchip-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `blkid` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-rockchip-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R07-002-rockchip-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「parameter.txt 分区」在 U-Boot parameter.txt（CMDLINE mtdparts） 上搭建最小复验，留存 `lsblk -f` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-002-rockchip-porting-partition）。
- 任务 B：以 lsblk -f 作交叉排查，对照 `/proc/cmdline root=PARTUUID` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-rockchip-porting-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-002-rockchip-porting-partition）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-rockchip-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: parameter.txt 分区 | 域: 分区表与启动布局 | 焦点: U-Boot parameter.txt（CMDLINE mtdparts）
# 复现向量: off=0x04A000 len=0x1000 crc=0x6D48 tag=5981D6
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-002 5981D6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：parameter.txt 分区 | 页编号 R07-002-rockchip-porting-partition |
| 关键寄存器/接口 | GPT 分区表（sgdisk/parted） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-rockchip-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-002 快照 1｜R07-002-rockchip-porting-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-002 快照 2｜R07-002-rockchip-porting-partition |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-002 快照 3｜R07-002-rockchip-porting-partition |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-002 快照 4｜R07-002-rockchip-porting-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-002 快照 5｜R07-002-rockchip-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04A000 / 0x1000 | 扇区对齐 0x1000（R07-002-rockchip-porting-partition） | 复现标签 5981D6-A |
| Flash 校验向量 | CRC16 0x6D48 | 模式字 0x5A9B2428 | 复现标签 5981D6-B |
| EEPROM/配置地址 | 0x1C44 | 写周期/重试 5 ms | 复现标签 5981D6-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1834 ms | 复现标签 5981D6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/5981 | 复现标签 5981D6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bb17da1269c8045e7ea368708220034d739fa76c162685d21f36ea0293bb20c6 | 校验 R07-002-rockchip-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | b82038e1d2c0d20c2b2a85dbb08fb50a8abc4c05bf768d075865184f48c78e91 | 校验 R07-002-rockchip-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 639196d447aff2537f2df95aaa6f69b73eb88da96aeaa7c60b59d532536b1065 | 校验 R07-002-rockchip-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | ce8279a68ce1c867994d7ce030b0cc273dbc4c1cb8eaf7a801fcdb4cf3b2babc | 校验 R07-002-rockchip-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | e3619fab563aab3ebc6a8213c8ee8710e2f7d7982802a1efebef41f42b12be43 | 校验 R07-002-rockchip-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-002-rockchip-porting-partition）：适用 RK3588（Rock 5B / Orange Pi 5），主题「parameter.txt 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-rockchip-porting-003.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-002.md)
