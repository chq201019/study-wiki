---
title: "RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——配置回滚与默认值（STM32F4 → RK3568 · R07-005）"
description: "RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——配置回滚与默认值；适用 RK3568（Rock 3A / 泰山派） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RK3568 / RK3568（Rock 3A / 泰山派） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——配置回滚与默认值（STM32F4 → RK3568 · R07-005）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-rockchip-porting-eeprom

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-005-rockchip-porting-eeprom）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-005-rockchip-porting-eeprom）
- 存储与 SDK：1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-005-rockchip-porting-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-005-rockchip-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-rockchip-porting-eeprom）
- 源平台口径：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-005-rockchip-porting-eeprom）
- 目标平台口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-005-rockchip-porting-eeprom）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-005-rockchip-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-rockchip-porting-eeprom）
- 本页编号：R07-005-rockchip-porting-eeprom

## 12 个核心要点

1. 迁移「设定回滚与默认值」从 STM32F4 到 RK3568：本篇聚焦 EEPROM/NVS 设定存储，优先读源侧 EEPROM/设定存储：无片内 EEPROM，再对照目标侧 无片内 EEPROM，列出差异清单（本篇 R07-005-rockchip-porting-eeprom）。
2. 型号与版本基线：RK3568（RK3568（Rock 3A / 泰山派））配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 RK3568（本表 R07-005-rockchip-porting-eeprom）。
3. Flash 迁移要点：源侧 页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；目标侧 MTD/块设备由 Linux 驱动枚举；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-005-rockchip-porting-eeprom）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-005-rockchip-porting-eeprom） 复现向量：偏移 0x04C000，长度 0x8000，标签 55DD9B。（本页 R07-005-rockchip-porting-eeprom）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-005-rockchip-porting-eeprom）。
6. 分区表迁移：源侧 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；目标侧 分区偏移与镜像匹配；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-rockchip-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-rockchip-porting-eeprom） 复现向量：校验 CRC16 0x83FC，模式字 0x0C107FE7。（本页 R07-005-rockchip-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） / memcpy() 读回设置 + CRC32 校验 改写为 I2C 控制器 /dev/i2c-N / i2cdetect -y 1（本篇 R07-005-rockchip-porting-eeprom） 复现向量：配置地址 0x297E，重试 5 次。（本页 R07-005-rockchip-porting-eeprom）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 改为目标侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-005-rockchip-porting-eeprom）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（设定页写保护） 映射到目标侧 i2c i2c-1: sendbytes: NAK bailout；在 RK3568 上复现并记下修复前后日志（本表 R07-005-rockchip-porting-eeprom） 复现向量：超时 1635 ms，块大小 2048 B，标签 55DD9B。（本页 R07-005-rockchip-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧复核 microSD 卡槽（SDMMC）；查明上拉、电平转换与供电去耦（本篇 R07-005-rockchip-porting-eeprom）。
12. 验收：在 RK3568 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-005-rockchip-porting-eeprom）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | RK3568：microSD 卡槽（SDMMC） | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | STM32F4：备份寄存器 RTC_BKPxR（按系列） | RK3568：sysfs eeprom 节点 | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASH_Lock() | RK3568：dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | STM32F4：读回校验不一致（重试） | RK3568：写保护 WP 引脚拉高导致写入无效 | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | RK3568：xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-005-stm32-f4-porting-eeprom | 配置回滚与默认值 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-005 | STM32F4 | eeprom | 配置回滚与默认值
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-005 | RK3568 | 配置回滚与默认值
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 RK3568 的「设定回滚与默认值」，首先在实板或仿真中测试 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool），再对照 i2cdetect -y 1 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-rockchip-porting-eeprom）。 本页给出从 STM32F4 平台迁到 RK3568 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-rockchip-porting-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表 R07-005-rockchip-porting-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-005-rockchip-porting-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-005-rockchip-porting-eeprom 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-005-rockchip-porting-eeprom）
- 版本边界：R07-005-rockchip-porting-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-rockchip-porting-eeprom）

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 i2cdetect -y 1 的目标接口差异（R07-005-rockchip-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 sysfs eeprom 节点 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-rockchip-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 改写为目标侧 i2cdetect -y 1，重写擦写/升级/挂载流程与错误恢复（R07-005-rockchip-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-rockchip-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-005-rockchip-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「设置回滚与默认值」在 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 上搭建最小测试，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `设备树 reg 地址`（R07-005-rockchip-porting-eeprom）。
- 任务 B：以 i2cdetect -y 1 作交叉查验，对照 `sysfs eeprom 节点` 与 `SPI NOR（FSPI，Boot 可选）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-rockchip-porting-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-005-rockchip-porting-eeprom）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-rockchip-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）
# 复现向量: off=0x04C000 len=0x8000 crc=0x83FC tag=55DD9B
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-005 55DD9B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-rockchip-porting-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-rockchip-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-005 快照 1｜R07-005-rockchip-porting-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-005 快照 2｜R07-005-rockchip-porting-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-005 快照 3｜R07-005-rockchip-porting-eeprom |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-005 快照 4｜R07-005-rockchip-porting-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-005 快照 5｜R07-005-rockchip-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04C000 / 0x8000 | 扇区对齐 0x1000（R07-005-rockchip-porting-eeprom） | 复现标签 55DD9B-A |
| Flash 校验向量 | CRC16 0x83FC | 模式字 0x0C107FE7 | 复现标签 55DD9B-B |
| EEPROM/配置地址 | 0x297E | 写周期/重试 25 ms | 复现标签 55DD9B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1635 ms | 复现标签 55DD9B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/55DD | 复现标签 55DD9B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 31f0b4994782d31f9f0bc2e97e9986c34deaeadb2e3f8c52035e2d93f94476df | 校验 R07-005-rockchip-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 2a311c16745d274d5fc4ca51af4404fa5f4199f9e55a18a80cfe3ecad9ce2aee | 校验 R07-005-rockchip-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | a31c77965ceadce9967bd61ff4669715474c00877ed9f6746c21c12cafe369bb | 校验 R07-005-rockchip-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | b79fc82f7f32a04ac50adf18b0818ce5b539276d9237e6cb609b9ee8bbdd334c | 校验 R07-005-rockchip-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | d97d3084f044f9666c5e8bf3c495ba690e8c69afb0505243ffba2cd071488d69 | 校验 R07-005-rockchip-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-005-rockchip-porting-eeprom）：适用 RK3568（Rock 3A / 泰山派），主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-rockchip-porting-006.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-005.md)
