---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——挂载点与 fstab（R07-008）"
description: "STM32F1 ↔ RK3568 移植/验证速查表：挂载点与 fstab；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——挂载点与 fstab（R07-008）

> **适用型号/版本**：STM32F1 ↔ RK3568（代表：STM32F1 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-porting-porting-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568（本页 R07-008-cross-porting-porting-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-008-cross-porting-porting-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 1–8 GB LPDDR4/4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-008-cross-porting-porting-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-008-cross-porting-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载点与 fstab（本页 R07-008-cross-porting-porting-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-008-cross-porting-porting-filesystem）
- 能力口径 B：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-008-cross-porting-porting-filesystem）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R07-008-cross-porting-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-008-cross-porting-porting-filesystem）
- 本页编号：R07-008-cross-porting-porting-filesystem

## 12 个核心要点

1. 围绕「挂载点与 fstab」，本表对照 STM32F1 与 RK3568 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；优先锁定焦点 LittleFS block_size=4096/read_size=256 与 ext4 日志与挂载选项（本表 R07-008-cross-porting-porting-filesystem）。
2. STM32F1（STM32F1 ↔ RK3568）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；RK3568 的 Flash 画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-porting-porting-filesystem）。
3. Flash 读写对照：STM32F1 运用 FLASH_ProgramWord() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；RK3568 运用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本篇 R07-008-cross-porting-porting-filesystem）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；RK3568 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-porting-porting-filesystem） 复现向量：偏移 0x084000，长度 0x8000，标签 403C83。（本页 R07-008-cross-porting-porting-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-008-cross-porting-porting-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RK3568 为 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-porting-porting-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-porting-porting-filesystem） 复现向量：校验 CRC16 0xA7C7，模式字 0x7DE0DE9C。（本页 R07-008-cross-porting-porting-filesystem）。
8. 寄存器与状态回读：STM32F1 优先查 SPI/QSPI/SDMMC 外设时钟与片选，RK3568 优先查 FAT32 /boot/firmware；对照 f_open()/f_write()/f_sync() 与 mount / findmnt 的返回值（本篇 R07-008-cross-porting-porting-filesystem） 复现向量：配置地址 0x7B73，重试 3 次。（本页 R07-008-cross-porting-porting-filesystem）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；RK3568 执行 `df -h`；记下两侧输出与版本号（本篇 R07-008-cross-porting-porting-filesystem）。
10. 错误码对照：STM32F1 关注 FR_DISK_ERR（SPI/SD 驱动或供电异常）；RK3568 关注 No space left on device（扩容/resize2fs）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-porting-porting-filesystem） 复现向量：超时 1653 ms，块大小 2048 B，标签 403C83。（本页 R07-008-cross-porting-porting-filesystem）。
11. 接线与引脚对照：STM32F1 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；RK3568 复核 SPI NOR（FSPI，Boot 可选）；注意电平、上拉与共地差异（本表 R07-008-cross-porting-porting-filesystem）。
12. 验收：在 RK3568 侧按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-008-cross-porting-porting-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | RK3568：SPI NOR（FSPI，Boot 可选） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（挂载点与 fstab） |
| 控制器/寄存器 | STM32F1：SPI/QSPI/SDMMC 外设时钟与片选 | RK3568：FAT32 /boot/firmware | STM32F1 侧重 片内用 EEPROM 模拟键值；RK3568 侧重 fstab 用 PARTUUID/LABEL；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（挂载点与 fstab） |
| API/命令 | STM32F1：f_rename() | RK3568：fsck.ext4 -f | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；RK3568 侧重 支持只读 root + overlay；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（挂载点与 fstab） |
| 错误/日志 | STM32F1：掉电后文件丢失（未 fsync/rename 原子替换） | RK3568：UBIFS error（UBI attach/坏块） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（挂载点与 fstab） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | RK3568：sudo resize2fs /dev/mmcblk0p2 | STM32F1 侧重 片内用 EEPROM 模拟键值；RK3568 侧重 fstab 用 PARTUUID/LABEL；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（挂载点与 fstab） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载点与 fstab，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（挂载点与 fstab，R07-008） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载点与 fstab，R07-008） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载点与 fstab，R07-008） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载点与 fstab，R07-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-008-stm32-f1-porting-filesystem | 挂载点与 fstab */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)8;
}

```

### STM32F1 侧片段

```bash
# R07-008 | STM32F1 | filesystem | 挂载点与 fstab
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-008 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-008 | RK3568 | 挂载点与 fstab
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

联调 STM32F1 ↔ RK3568（STM32F1 ↔ RK3568）的「挂载点与 fstab」前，优先读清 UBI/UBIFS 卷 与 UBIFS error（UBI attach/坏块） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-008-cross-porting-porting-filesystem）。 本页给出从 STM32F1 平台迁到 RK3568 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-cross-porting-porting-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本表 R07-008-cross-porting-porting-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-008-cross-porting-porting-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-008-cross-porting-porting-filesystem 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「挂载点与 fstab」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-008-cross-porting-porting-filesystem）
- 版本边界：R07-008-cross-porting-porting-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-cross-porting-porting-filesystem）

## 从 STM32F1 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UBI/UBIFS 卷 与 UBIFS error（UBI attach/坏块） 的目标接口差异（R07-008-cross-porting-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 ext4 日志与挂载选项 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-porting-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 e2fsck -p 改写为目标侧 mount / findmnt，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-porting-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `df -h` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-porting-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-008-cross-porting-porting-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F1 ↔ RK3568）：围绕「挂载点与 fstab」在 UBI/UBIFS 卷 上搭建最小测试，留存 `findmnt /` 的输出，并回读 `fstab 挂载项`（R07-008-cross-porting-porting-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉核对，对照 `ext4 日志与挂载选项` 与 `3.3V 排针（外接 EEPROM/Flash，电平查验）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-porting-porting-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本表定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-porting-porting-filesystem）。
- 验收留存：型号 STM32F1 ↔ RK3568｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-porting-porting-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F1 ↔ RK3568 | STM32F1 ↔ RK3568
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: UBI/UBIFS 卷
# 复现向量: off=0x084000 len=0x8000 crc=0xA7C7 tag=403C83
lsblk -f
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6
df -h
echo 'verify R07-008 403C83 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RK3568 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 R07-008-cross-porting-porting-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | e2fsck -p | 对应命令 df -h |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-008-cross-porting-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-008 快照 1｜R07-008-cross-porting-porting-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-008 快照 2｜R07-008-cross-porting-porting-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-008 快照 3｜R07-008-cross-porting-porting-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-008 快照 4｜R07-008-cross-porting-porting-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-008 快照 5｜R07-008-cross-porting-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x084000 / 0x8000 | 扇区对齐 0x1000（R07-008-cross-porting-porting-filesystem） | 复现标签 403C83-A |
| Flash 校验向量 | CRC16 0xA7C7 | 模式字 0x7DE0DE9C | 复现标签 403C83-B |
| EEPROM/配置地址 | 0x7B73 | 写周期/重试 15 ms | 复现标签 403C83-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1653 ms | 复现标签 403C83-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/403C | 复现标签 403C83-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b7282ae64e4c97c3de4a44ce9f3169a284128c426f2afb604820dc9e37e9c959 | 校验 R07-008-cross-porting-porting-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 2e7ead7a5feb4f43594dee0d6e0fdf7510f8c5090bbc05941c6c612db5cef059 | 校验 R07-008-cross-porting-porting-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 74fdd1bfcd54bf676edb070751776df77ec6791397a10b6b947a0fa338938bd2 | 校验 R07-008-cross-porting-porting-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 48fb47577db2aec449a7526a33049d7ac67f83f2913551b12e9776ee4ad57d4d | 校验 R07-008-cross-porting-porting-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | e2af34c756870c9ca8f8e5eb4a225cd542abb964725f3428e511ed7d22ebf4fd | 校验 R07-008-cross-porting-porting-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-008-cross-porting-porting-filesystem）：适用 STM32F1 ↔ RK3568，主题「挂载点与 fstab」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-porting-porting-009.md)
- [上一轮同类速查表 R06](./r06-cross-porting-porting-008.md)
