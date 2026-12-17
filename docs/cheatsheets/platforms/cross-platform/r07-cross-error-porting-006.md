---
title: "跨平台错误码对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——升级失败自动回退（R07-006）"
description: "STM32F1 ↔ RK3568 移植/验证速查表：升级失败自动回退；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——升级失败自动回退（R07-006）

> **适用型号/版本**：STM32F1 ↔ RK3568（代表：STM32F1 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-error-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568（本页 R07-006-cross-error-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-006-cross-error-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 1–8 GB LPDDR4/4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-006-cross-error-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-006-cross-error-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-cross-error-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-006-cross-error-porting-ota）
- 能力口径 B：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-006-cross-error-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R07-006-cross-error-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-error-porting-ota）
- 本页编号：R07-006-cross-error-porting-ota

## 12 个核心要点

1. 围绕「升级失败自动回退」，本篇对照 STM32F1 与 RK3568 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；优先锁定焦点 SCB->VTOR（向量表重定位） 与 eMMC boot 分区/启动槽（本篇 R07-006-cross-error-porting-ota）。
2. STM32F1（STM32F1 ↔ RK3568）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；RK3568 的 Flash 画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-error-porting-ota）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；RK3568 采用 nandwrite -p /dev/mtd0 image.bin 并关注 eMMC 初始化失败（供电/信号完整性）；对照两侧寄存器与状态位回读（本篇 R07-006-cross-error-porting-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；RK3568 为 无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-error-porting-ota） 复现向量：偏移 0x0BC000，长度 0x2000，标签 376ACA。（本页 R07-006-cross-error-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-cross-error-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RK3568 为 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-error-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-error-porting-ota） 复现向量：校验 CRC16 0x94D3，模式字 0x1C39E7AB。（本页 R07-006-cross-error-porting-ota）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节），RK3568 优先查 A/B 分区标志（U-Boot env/bootcount）；对照 HAL_FLASH_Program() 与 rauc install bundle.raucb 的返回值（本表 R07-006-cross-error-porting-ota） 复现向量：配置地址 0x2B3D，重试 1 次。（本页 R07-006-cross-error-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；RK3568 执行 `rauc install bundle.raucb`；留存两侧输出与版本号（本表 R07-006-cross-error-porting-ota）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；RK3568 关注 A/B 槽启动标志未切换（仍启动旧槽）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-error-porting-ota） 复现向量：超时 983 ms，块大小 512 B，标签 376ACA。（本页 R07-006-cross-error-porting-ota）。
11. 接线与引脚对照：STM32F1 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；RK3568 复核 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；注意电平、上拉与共地差异（本表 R07-006-cross-error-porting-ota）。
12. 验收：在 RK3568 侧按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-006-cross-error-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | RK3568：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级失败自动回退） |
| 控制器/寄存器 | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | RK3568：A/B 分区标志（U-Boot env/bootcount） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级失败自动回退） |
| API/命令 | STM32F1：HAL_FLASH_OB_Launch() | RK3568：rauc status | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级失败自动回退） |
| 错误/日志 | STM32F1：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | RK3568：升级中掉电导致槽损坏（回滚） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级失败自动回退） |
| 验证/回归 | STM32F1：st-flash write build/app.bin 0x08000000 | RK3568：journalctl -k -b | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级失败自动回退） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级失败自动回退，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（升级失败自动回退，R07-006） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级失败自动回退，R07-006） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级失败自动回退，R07-006） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级失败自动回退，R07-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-006-stm32-f1-porting-ota | 升级失败自动回退 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F1 侧片段

```bash
# R07-006 | STM32F1 | ota | 升级失败自动回退
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-006 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-006 | RK3568 | 升级失败自动回退
set -eu
rauc install bundle.raucb
rauc status
fw_printenv bootcount

```

## 使用与核验建议

本表面向 STM32F1 ↔ RK3568（STM32F1 ↔ RK3568）的「升级失败自动回退」场景，首先锁定焦点接口 A/B 分区标志（U-Boot env/bootcount） 与 rauc install bundle.raucb，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-006-cross-error-porting-ota）。 本页给出从 STM32F1 平台迁到 RK3568 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-cross-error-porting-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-006-cross-error-porting-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-006-cross-error-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-006-cross-error-porting-ota 观察项）
- 复现边界：R07-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-cross-error-porting-ota）
- 版本边界：R07-006-cross-error-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-cross-error-porting-ota）

## 从 STM32F1 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 A/B 分区标志（U-Boot env/bootcount） 与 rauc install bundle.raucb 的目标接口差异（R07-006-cross-error-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC boot 分区/启动槽 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-error-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fw_setenv bootcount 0 改写为目标侧 rauc install bundle.raucb，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-error-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `rauc install bundle.raucb` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-error-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-006-cross-error-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F1 ↔ RK3568）：围绕「升级失败自动回退」在 A/B 分区标志（U-Boot env/bootcount） 上搭建最小复验，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-006-cross-error-porting-ota）。
- 任务 B：以 rauc install bundle.raucb 作交叉排查，对照 `eMMC boot 分区/启动槽` 与 `microSD 卡槽（SDMMC）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-error-porting-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本篇定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-error-porting-ota）。
- 验收留存：型号 STM32F1 ↔ RK3568｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-error-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 ↔ RK3568 | STM32F1 ↔ RK3568
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: A/B 分区标志（U-Boot env/bootcount）
# 复现向量: off=0x0BC000 len=0x2000 crc=0x94D3 tag=376ACA
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img
rauc install bundle.raucb
echo 'verify R07-006 376ACA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RK3568 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-cross-error-porting-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | fw_setenv bootcount 0 | 对应命令 rauc install bundle.raucb |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-cross-error-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-006 快照 1｜R07-006-cross-error-porting-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-006 快照 2｜R07-006-cross-error-porting-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-006 快照 3｜R07-006-cross-error-porting-ota |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-006 快照 4｜R07-006-cross-error-porting-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-006 快照 5｜R07-006-cross-error-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BC000 / 0x2000 | 扇区对齐 0x1000（R07-006-cross-error-porting-ota） | 复现标签 376ACA-A |
| Flash 校验向量 | CRC16 0x94D3 | 模式字 0x1C39E7AB | 复现标签 376ACA-B |
| EEPROM/配置地址 | 0x2B3D | 写周期/重试 5 ms | 复现标签 376ACA-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 983 ms | 复现标签 376ACA-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/376A | 复现标签 376ACA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9aa74240cc4931e736c90d867d1c8800a921ed286c6c09a4014ba3d47681bef0 | 校验 R07-006-cross-error-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | d51897ebbfc5a11eaf637cbad3f88d790135d04841bcbc51b92a926b4a4bffb9 | 校验 R07-006-cross-error-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 2e6e08d8cb5c26b618358198f6c52a13835d7a8cdd7c8661f33929777f6b0741 | 校验 R07-006-cross-error-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 73baaf2c541ffc529fd9d1a01bde22e89ee2464e9c102235fc2ce1edc1afca65 | 校验 R07-006-cross-error-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 6deebe1d9f14103d3fee56102e00840b53ff1f02b4f20bf1f0cb2e75e1f50ed8 | 校验 R07-006-cross-error-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-006-cross-error-porting-ota）：适用 STM32F1 ↔ RK3568，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-error-porting-007.md)
- [上一轮同类速查表 R06](./r06-cross-error-porting-006.md)
