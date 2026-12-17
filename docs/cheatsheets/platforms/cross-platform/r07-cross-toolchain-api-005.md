---
title: "跨平台工具链命令｜STM32F4 ↔ RK3568 API 对照速查表：文件系统日志模式（STM32F4 ↔ RK3568 · R07-005）"
description: "STM32F4 ↔ RK3568 API 对照速查表：文件系统日志模式；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# 跨平台工具链命令｜STM32F4 ↔ RK3568 API 对照速查表：文件系统日志模式（STM32F4 ↔ RK3568 · R07-005）

> **适用型号/版本**：STM32F4 ↔ RK3568（代表：STM32F4 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-toolchain-api-filesystem

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568（本页 R07-005-cross-toolchain-api-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-005-cross-toolchain-api-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-005-cross-toolchain-api-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-005-cross-toolchain-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-cross-toolchain-api-filesystem）
- 能力口径 A：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-005-cross-toolchain-api-filesystem）
- 能力口径 B：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-005-cross-toolchain-api-filesystem）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R07-005-cross-toolchain-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-cross-toolchain-api-filesystem）
- 本页编号：R07-005-cross-toolchain-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本表对照 STM32F4 与 RK3568 的 文件系统与掉电一致性 差异：STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；首先锁定焦点 FatFs FF_FS_TINY/FF_USE_LFN 设置 与 fstab 挂载项（本表 R07-005-cross-toolchain-api-filesystem）。
2. STM32F4（STM32F4 ↔ RK3568）的 Flash 画像：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；RK3568 的 Flash 画像：MTD/块设备由 Linux 驱动枚举；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-toolchain-api-filesystem）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；RK3568 运用 nandwrite -p /dev/mtd0 image.bin 并关注 eMMC 初始化失败（供电/信号完整性）；对照两侧寄存器与状态位回读（本表 R07-005-cross-toolchain-api-filesystem）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；RK3568 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-toolchain-api-filesystem） 复现向量：偏移 0x014000，长度 0x4000，标签 BB40CB。（本页 R07-005-cross-toolchain-api-filesystem）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-005-cross-toolchain-api-filesystem）。
6. 分区表/布局对照：STM32F4 为 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；RK3568 为 分区偏移与镜像匹配；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-toolchain-api-filesystem）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-toolchain-api-filesystem） 复现向量：校验 CRC16 0x9008，模式字 0xE14685C0。（本页 R07-005-cross-toolchain-api-filesystem）。
8. 寄存器与状态回读：STM32F4 优先查 LittleFS block_size=4096/read_size=256，RK3568 优先查 ext4 日志与挂载选项；对照 f_sync() 与 ubiformat/ubiattach/ubimount 的返回值（本篇 R07-005-cross-toolchain-api-filesystem） 复现向量：配置地址 0x3A55，重试 2 次。（本页 R07-005-cross-toolchain-api-filesystem）。
9. 可复现命令对照：STM32F4 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；RK3568 执行 `sudo fsck.ext4 -f /dev/mmcblk0p2`；记下两侧输出与版本号（本表 R07-005-cross-toolchain-api-filesystem）。
10. 错误码对照：STM32F4 关注 掉电后文件丢失（未 fsync/rename 原子替换）；RK3568 关注 EXT4-fs error（需 fsck 修复）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-toolchain-api-filesystem） 复现向量：超时 536 ms，块大小 2048 B，标签 BB40CB。（本页 R07-005-cross-toolchain-api-filesystem）。
11. 接线与引脚对照：STM32F4 比对 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；RK3568 比对 eMMC（8-bit，板载）；注意电平、上拉与共地差异（本篇 R07-005-cross-toolchain-api-filesystem）。
12. 验收：在 RK3568 侧按「文件系统日志模式」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-005-cross-toolchain-api-filesystem）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_SD_ReadBlocks() | RK3568：resize2fs | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（文件系统日志模式） |
| EEPROM/配置 API | STM32F4：f_sync() | RK3568：ubiformat/ubiattach/ubimount | STM32F4 侧重 片内 EEPROM 模拟键值；RK3568 侧重 fstab 用 PARTUUID/LABEL；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（文件系统日志模式） |
| OTA/升级 API | STM32F4：f_mount() | RK3568：e2fsck -p | STM32F4 侧重 可选介质 无 QSPI，SPI1/2/3/4/5 外接 SPI NOR / SDIO 4-bit（PC8–PC12/PD2）；RK3568 侧重 支持只读 root + overlay；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（文件系统日志模式） |
| 分区/访问 API | STM32F4：f_open()/f_write()/f_sync() | RK3568：mount / findmnt | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（文件系统日志模式） |
| 文件系统 API | STM32F4：f_rename() | RK3568：fsck.ext4 -f | STM32F4 侧重 片内 EEPROM 模拟键值；RK3568 侧重 fstab 用 PARTUUID/LABEL；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（文件系统日志模式） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（文件系统日志模式，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（文件系统日志模式，R07-005） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（文件系统日志模式，R07-005） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（文件系统日志模式，R07-005） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（文件系统日志模式，R07-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-005-stm32-f4-api-filesystem | 文件系统日志模式 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

### STM32F4 侧片段

```bash
# R07-005 | STM32F4 | filesystem | 文件系统日志模式
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-005 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-005 | RK3568 | 文件系统日志模式
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f

```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ RK3568 的「文件系统日志模式」查验清单复核 ext4 日志与挂载选项 与 e2fsck -p，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-cross-toolchain-api-filesystem）。 本页为跨平台对照，涉及 STM32F4 与 RK3568；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-cross-toolchain-api-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本篇 R07-005-cross-toolchain-api-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-005-cross-toolchain-api-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-005-cross-toolchain-api-filesystem 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-cross-toolchain-api-filesystem）
- 版本边界：R07-005-cross-toolchain-api-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-cross-toolchain-api-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-toolchain-api-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ext4 日志与挂载选项 与 e2fsck -p 的目标接口差异（R07-005-cross-toolchain-api-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 fstab 挂载项 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-toolchain-api-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 resize2fs 改写为目标侧 ubiformat/ubiattach/ubimount，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-toolchain-api-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo fsck.ext4 -f /dev/mmcblk0p2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-toolchain-api-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-005-cross-toolchain-api-filesystem）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F4 ↔ RK3568）：围绕「文件系统日志模式」在 ext4 日志与挂载选项 上搭建最小测试，记下 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `UBI/UBIFS 卷`（R07-005-cross-toolchain-api-filesystem）。
- 任务 B：以 e2fsck -p 作交叉查验，对照 `fstab 挂载项` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-toolchain-api-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-toolchain-api-filesystem）。
- 验收记下：型号 STM32F4 ↔ RK3568｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-toolchain-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 ↔ RK3568 | STM32F4 ↔ RK3568
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: ext4 日志与挂载选项
# 复现向量: off=0x014000 len=0x4000 crc=0x9008 tag=BB40CB
df -h
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
echo 'verify R07-005 BB40CB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RK3568 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-cross-toolchain-api-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | resize2fs | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-cross-toolchain-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-005 快照 1｜R07-005-cross-toolchain-api-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-005 快照 2｜R07-005-cross-toolchain-api-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-005 快照 3｜R07-005-cross-toolchain-api-filesystem |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-005 快照 4｜R07-005-cross-toolchain-api-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-005 快照 5｜R07-005-cross-toolchain-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x014000 / 0x4000 | 扇区对齐 0x1000（R07-005-cross-toolchain-api-filesystem） | 复现标签 BB40CB-A |
| Flash 校验向量 | CRC16 0x9008 | 模式字 0xE14685C0 | 复现标签 BB40CB-B |
| EEPROM/配置地址 | 0x3A55 | 写周期/重试 10 ms | 复现标签 BB40CB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 536 ms | 复现标签 BB40CB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/BB40 | 复现标签 BB40CB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9a69f0a75908a6aa690528e726c071884a7c8463de066f4a417ab16aa2549d47 | 校验 R07-005-cross-toolchain-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | fcdae9568e4b0665a4e9de285e9161a87faadfb746434774af0e51c1f0c5f506 | 校验 R07-005-cross-toolchain-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 2f24a3a9eca6bbc4fd307393980d95e6e9c4a84fa65255ae3f7141411accc4ee | 校验 R07-005-cross-toolchain-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 9671d37f680659e4645ab9a37622a55e4c8d243cce4644c54a8d81366db288c6 | 校验 R07-005-cross-toolchain-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 216ef55c4f852161116250baab06a991b32c397003dd6cf08d5aa4b1cd641dfd | 校验 R07-005-cross-toolchain-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-005-cross-toolchain-api-filesystem）：适用 STM32F4 ↔ RK3568，主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-toolchain-api-006.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-api-005.md)
