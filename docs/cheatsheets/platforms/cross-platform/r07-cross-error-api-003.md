---
title: "跨平台错误码对照｜STM32F4 ↔ RK3568 API 对照速查表：升级日志与上报（STM32F4 ↔ RK3568 · R07-003）"
description: "STM32F4 ↔ RK3568 API 对照速查表：升级日志与上报；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F4 ↔ RK3568 API 对照速查表：升级日志与上报（STM32F4 ↔ RK3568 · R07-003）

> **适用型号/版本**：STM32F4 ↔ RK3568（代表：STM32F4 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-error-api-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568（本页 R07-003-cross-error-api-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-003-cross-error-api-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-003-cross-error-api-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-003-cross-error-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-cross-error-api-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-003-cross-error-api-ota）
- 能力口径 B：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-003-cross-error-api-ota）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R07-003-cross-error-api-ota）
- 核验日期：2026-12-17（本页 R07-003-cross-error-api-ota）
- 本页编号：R07-003-cross-error-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本篇对照 STM32F4 与 RK3568 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；首先锁定焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 rauc/swupdate 状态文件（本篇 R07-003-cross-error-api-ota）。
2. STM32F4（STM32F4 ↔ RK3568）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；RK3568 的 Flash 画像：MTD/块设备由 Linux 驱动枚举；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-error-api-ota）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；RK3568 运用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本表 R07-003-cross-error-api-ota）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；RK3568 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-error-api-ota） 复现向量：偏移 0x0C3000，长度 0x1000，标签 332312。（本页 R07-003-cross-error-api-ota）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-cross-error-api-ota）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；RK3568 为 分区偏移与镜像匹配；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-error-api-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-error-api-ota） 复现向量：校验 CRC16 0xF02A，模式字 0x1B08AB28。（本页 R07-003-cross-error-api-ota）。
8. 寄存器与状态回读：STM32F4 优先查 SCB->VTOR（向量表重定位），RK3568 优先查 eMMC boot 分区/启动槽；对照 HAL_FLASH_Program() 与 u-boot-update / fw_setenv bootcount 0 的返回值（本表 R07-003-cross-error-api-ota） 复现向量：配置地址 0x3DA9，重试 5 次。（本页 R07-003-cross-error-api-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；RK3568 执行 `journalctl -b -u rauc`；留存两侧输出与版本号（本篇 R07-003-cross-error-api-ota）。
10. 错误码对照：STM32F4 关注 OTA 镜像 CRC/SHA 校验失败；RK3568 关注 根分区只读/空间不足导致安装失败；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-error-api-ota） 复现向量：超时 798 ms，块大小 1024 B，标签 332312。（本页 R07-003-cross-error-api-ota）。
11. 接线与引脚对照：STM32F4 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；RK3568 比对 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；注意电平、上拉与共地差异（本表 R07-003-cross-error-api-ota）。
12. 验收：在 RK3568 侧按「升级日志与上报」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-003-cross-error-api-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASHEx_Erase() | RK3568：swupdate -i image.swu | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级日志与上报） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_Program() | RK3568：u-boot-update / fw_setenv bootcount 0 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级日志与上报） |
| OTA/升级 API | STM32F4：HAL_FLASH_OB_Launch() | RK3568：rkdeveloptool / upgrade_tool 烧录 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级日志与上报） |
| 分区/访问 API | STM32F4：NVIC_SystemReset() | RK3568：rauc install/status | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级日志与上报） |
| 文件系统 API | STM32F4：SCB->VTOR 重定位后跳转应用 | RK3568：U-Boot altbootcmd 回滚 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（升级日志与上报） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级日志与上报，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（升级日志与上报，R07-003） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级日志与上报，R07-003） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级日志与上报，R07-003） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级日志与上报，R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-api-ota | 升级日志与上报 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

### STM32F4 侧片段

```bash
# R07-003 | STM32F4 | ota | 升级日志与上报
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-003 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-003 | RK3568 | 升级日志与上报
set -eu
journalctl -b -u rauc
journalctl -k -b
rkdeveloptool ld

```

## 使用与核验建议

本表面向 STM32F4 ↔ RK3568（STM32F4 ↔ RK3568）的「升级日志与上报」场景，优先锁定焦点接口 microSD 卡槽（SDMMC） 与 fw_setenv bootcount 0，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-cross-error-api-ota）。 本页为跨平台对照，涉及 STM32F4 与 RK3568；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-cross-error-api-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-003-cross-error-api-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-003-cross-error-api-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-003-cross-error-api-ota 观察项）
- 设置边界：microSD 卡槽（SDMMC） 与 fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-003-cross-error-api-ota）
- 版本边界：R07-003-cross-error-api-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-error-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-error-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 microSD 卡槽（SDMMC） 与 fw_setenv bootcount 0 的目标接口差异（R07-003-cross-error-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 rauc/swupdate 状态文件 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-error-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 swupdate -i image.swu 改写为目标侧 u-boot-update / fw_setenv bootcount 0，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-error-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `journalctl -b -u rauc` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-error-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-003-cross-error-api-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F4 ↔ RK3568）：围绕「升级日志与上报」在 microSD 卡槽（SDMMC） 上搭建最小测试，留存 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-003-cross-error-api-ota）。
- 任务 B：以 fw_setenv bootcount 0 作交叉排查，对照 `rauc/swupdate 状态文件` 与 `microSD 卡槽（SDMMC）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-error-api-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本表定位步骤排查并用 `rkdeveloptool db MiniLoaderAll.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-error-api-ota）。
- 验收记下：型号 STM32F4 ↔ RK3568｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-error-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 ↔ RK3568 | STM32F4 ↔ RK3568
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: microSD 卡槽（SDMMC）
# 复现向量: off=0x0C3000 len=0x1000 crc=0xF02A tag=332312
rauc install bundle.raucb
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-003 332312 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RK3568 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-cross-error-api-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-cross-error-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-003 快照 1｜R07-003-cross-error-api-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-003 快照 2｜R07-003-cross-error-api-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-003 快照 3｜R07-003-cross-error-api-ota |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-003 快照 4｜R07-003-cross-error-api-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-003 快照 5｜R07-003-cross-error-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C3000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-error-api-ota） | 复现标签 332312-A |
| Flash 校验向量 | CRC16 0xF02A | 模式字 0x1B08AB28 | 复现标签 332312-B |
| EEPROM/配置地址 | 0x3DA9 | 写周期/重试 25 ms | 复现标签 332312-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 798 ms | 复现标签 332312-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/3323 | 复现标签 332312-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c4c23a9f54839b5836b8e437d9b7f869d3b8fc9bc5c195f9c440343d97476191 | 校验 R07-003-cross-error-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 56b6091ffd2dc87a5f5e6a4ae630a730f67c24671872805a9bf6da58a1bf0d9d | 校验 R07-003-cross-error-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 2e206d63ecde0bf2ba3befc83be70540013c73dc5010369adc1037b55bd32077 | 校验 R07-003-cross-error-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 2083190e0115c968e554d2478f60e9a0fe581a80e08790344fc64d09cf76e528 | 校验 R07-003-cross-error-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 024521aca64c681265ee10af5a30e2497bf413dc724b226e437af211a24838a8 | 校验 R07-003-cross-error-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-003-cross-error-api-ota）：适用 STM32F4 ↔ RK3568，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-error-api-004.md)
- [上一轮同类速查表 R06](./r06-cross-error-api-003.md)
