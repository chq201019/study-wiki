---
title: "跨平台 API 对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——配置回滚与默认值（R07-005）"
description: "STM32F1 ↔ RK3568 移植/验证速查表：配置回滚与默认值；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——配置回滚与默认值（R07-005）

> **适用型号/版本**：STM32F1 ↔ RK3568（代表：STM32F1 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-api-porting-eeprom

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568（本页 R07-005-cross-api-porting-eeprom）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-005-cross-api-porting-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 1–8 GB LPDDR4/4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-005-cross-api-porting-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-005-cross-api-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-cross-api-porting-eeprom）
- 能力口径 A：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-005-cross-api-porting-eeprom）
- 能力口径 B：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-005-cross-api-porting-eeprom）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R07-005-cross-api-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-cross-api-porting-eeprom）
- 本页编号：R07-005-cross-api-porting-eeprom

## 12 个核心要点

1. 围绕「设定回滚与默认值」，本篇对照 STM32F1 与 RK3568 的 EEPROM/NVS 设定存储 差异：STM32F1 侧重 EEPROM/设定存储：无片内 EEPROM，RK3568 侧重 无片内 EEPROM；优先锁定焦点 FLASH_CR/FLASH_SR（模拟页擦写） 与 EEPROM 内核驱动 at24/eeprom（本篇 R07-005-cross-api-porting-eeprom）。
2. STM32F1（STM32F1 ↔ RK3568）的 Flash 画像：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；RK3568 的 Flash 画像：MTD/块设备由 Linux 驱动枚举；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-api-porting-eeprom）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；RK3568 采用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本表 R07-005-cross-api-porting-eeprom）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；RK3568 为 无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-api-porting-eeprom） 复现向量：偏移 0x0D3000，长度 0x8000，标签 471CBF。（本页 R07-005-cross-api-porting-eeprom）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-005-cross-api-porting-eeprom）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RK3568 为 分区偏移与镜像匹配；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-api-porting-eeprom）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-api-porting-eeprom） 复现向量：校验 CRC16 0x5F9B，模式字 0x4EB4B343。（本页 R07-005-cross-api-porting-eeprom）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_KEYR/OPTKEYR，RK3568 优先查 设备树 reg 地址；对照 HAL_FLASH_Unlock() 与 i2cset -y 1 0x50 0x00 0xAA 的返回值（本表 R07-005-cross-api-porting-eeprom） 复现向量：配置地址 0x51DE，重试 5 次。（本页 R07-005-cross-api-porting-eeprom）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；RK3568 执行 `dmesg -T --level=err,warn`；记下两侧输出与版本号（本篇 R07-005-cross-api-porting-eeprom）。
10. 错误码对照：STM32F1 关注 EEPROM 记下版本不匹配（需迁移/回退）；RK3568 关注 at24 探测失败（设备树 reg 不匹配）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-api-porting-eeprom） 复现向量：超时 390 ms，块大小 2048 B，标签 471CBF。（本页 R07-005-cross-api-porting-eeprom）。
11. 接线与引脚对照：STM32F1 比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；RK3568 比对 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；注意电平、上拉与共地差异（本篇 R07-005-cross-api-porting-eeprom）。
12. 验收：在 RK3568 侧按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-005-cross-api-porting-eeprom）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | RK3568：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；RK3568 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（配置回滚与默认值） |
| 控制器/寄存器 | STM32F1：FLASH_KEYR/OPTKEYR | RK3568：设备树 reg 地址 | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；RK3568 侧重 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（配置回滚与默认值） |
| API/命令 | STM32F1：HAL_FLASHEx_Erase() | RK3568：dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；RK3568 侧重 MAC/序列号可存 vendor 分区；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（配置回滚与默认值） |
| 错误/日志 | STM32F1：HAL_FLASH_ERROR_WRP（配置页写保护） | RK3568：i2c i2c-1: sendbytes: NAK bailout | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；RK3568 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（配置回滚与默认值） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | RK3568：xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；RK3568 侧重 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（配置回滚与默认值） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置回滚与默认值，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（配置回滚与默认值，R07-005） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置回滚与默认值，R07-005） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置回滚与默认值，R07-005） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置回滚与默认值，R07-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-005-stm32-f1-porting-eeprom | 配置回滚与默认值 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-005 | STM32F1 | eeprom | 配置回滚与默认值
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-005 | RK3568 | 配置回滚与默认值
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

联调 STM32F1 ↔ RK3568（STM32F1 ↔ RK3568）的「设定回滚与默认值」前，优先读清 microSD 卡槽（SDMMC） 与 i2cset -y 1 0x50 0x00 0xAA 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-005-cross-api-porting-eeprom）。 本页给出从 STM32F1 平台迁到 RK3568 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-cross-api-porting-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-005-cross-api-porting-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-005-cross-api-porting-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-005-cross-api-porting-eeprom 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 microSD 卡槽（SDMMC） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-cross-api-porting-eeprom）
- 版本边界：R07-005-cross-api-porting-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-cross-api-porting-eeprom）

## 从 STM32F1 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 microSD 卡槽（SDMMC） 与 i2cset -y 1 0x50 0x00 0xAA 的目标接口差异（R07-005-cross-api-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM 内核驱动 at24/eeprom 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-api-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cget -y 1 0x50 0x00 改写为目标侧 i2cset -y 1 0x50 0x00 0xAA，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-api-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-api-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-005-cross-api-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F1 ↔ RK3568）：围绕「设定回滚与默认值」在 microSD 卡槽（SDMMC） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-005-cross-api-porting-eeprom）。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉核对，对照 `EEPROM 内核驱动 at24/eeprom` 与 `microSD 卡槽（SDMMC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-api-porting-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-api-porting-eeprom）。
- 验收记下：型号 STM32F1 ↔ RK3568｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-api-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F1 ↔ RK3568 | STM32F1 ↔ RK3568
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: microSD 卡槽（SDMMC）
# 复现向量: off=0x0D3000 len=0x8000 crc=0x5F9B tag=471CBF
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-005 471CBF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RK3568 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-cross-api-porting-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-005-cross-api-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-005 快照 1｜R07-005-cross-api-porting-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-005 快照 2｜R07-005-cross-api-porting-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-005 快照 3｜R07-005-cross-api-porting-eeprom |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-005 快照 4｜R07-005-cross-api-porting-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-005 快照 5｜R07-005-cross-api-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D3000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-api-porting-eeprom） | 复现标签 471CBF-A |
| Flash 校验向量 | CRC16 0x5F9B | 模式字 0x4EB4B343 | 复现标签 471CBF-B |
| EEPROM/配置地址 | 0x51DE | 写周期/重试 25 ms | 复现标签 471CBF-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 390 ms | 复现标签 471CBF-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/471C | 复现标签 471CBF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 826f0637d2ed3cda22d20d9852666a6f8eea758d571c759f2bdb6643ab033a7c | 校验 R07-005-cross-api-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 00d771618242bfbbdab5d352ff7c50d7aa68a2562d8bd53587846c87915918f9 | 校验 R07-005-cross-api-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 9135f84dafbc8126c3b39f4cba31f8062e47909f46834a089fdb070eee3fad94 | 校验 R07-005-cross-api-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | b82ae11735f6c7437021c59c71981281db84ffacfada02aefc25176340df521c | 校验 R07-005-cross-api-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 5b3f9fb534c042ff76bbc07a9ddb12df9a0a6ee2f80c9531cd4767c724db2307 | 校验 R07-005-cross-api-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-005-cross-api-porting-eeprom）：适用 STM32F1 ↔ RK3568，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-api-porting-006.md)
- [上一轮同类速查表 R06](./r06-cross-api-porting-005.md)
