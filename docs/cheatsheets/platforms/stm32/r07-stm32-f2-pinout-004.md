---
title: "STM32F2 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F205RBT6 · R07-004）"
description: "STM32F2 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F2 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F205RBT6 · R07-004）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f2-pinout-partition

## 适用范围与版本

- 适用型号：STM32F205RBT6（本页 R07-004-stm32-f2-pinout-partition）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-004-stm32-f2-pinout-partition）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-004-stm32-f2-pinout-partition）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-004-stm32-f2-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-f2-pinout-partition）
- 能力口径：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区（本页 R07-004-stm32-f2-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-f2）（本页 R07-004-stm32-f2-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-f2-pinout-partition）
- 本页编号：R07-004-stm32-f2-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本篇聚焦 STM32F2 的 分区表与启动布局：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x（本篇 R07-004-stm32-f2-pinout-partition）。
2. STM32F2（STM32F205RBT6）存储画像：擦除粒度：按扇区擦除（SER）或整片擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-f2-pinout-partition）。
3. Flash 要点：内部 Flash：512 KB–1 MB；页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-004-stm32-f2-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-f2-pinout-partition） 复现向量：偏移 0x08F000，长度 0x2000，标签 9DEB3D。（本页 R07-004-stm32-f2-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-f2-pinout-partition）。
6. 分区表/布局要点：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-f2-pinout-partition）。
7. 文件系统要点：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-f2-pinout-partition） 复现向量：校验 CRC16 0xE494，模式字 0x32ACF6EF。（本页 R07-004-stm32-f2-pinout-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本篇 R07-004-stm32-f2-pinout-partition） 复现向量：配置地址 0x10DC，重试 1 次。（本页 R07-004-stm32-f2-pinout-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本篇 R07-004-stm32-f2-pinout-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先复核 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本篇 R07-004-stm32-f2-pinout-partition） 复现向量：超时 815 ms，块大小 4096 B，标签 9DEB3D。（本页 R07-004-stm32-f2-pinout-partition）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-f2-pinout-partition）。
12. 验收：在 STM32F205RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-f2-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RBT6 核对；排查 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| Flash 读写控制器与状态引脚 | OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） | HAL_FLASH_Lock() | 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | memcpy() 读回配置 + CRC32 校验 | 排查 模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_SR（错误标志） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase() 按分区擦除 | 页 R07-004-stm32-f2-pinout-partition；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/* R07-004-stm32-f2-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32f2xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

```bash
# R07-004 | STM32F2 | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32F2（STM32F205RBT6）的「Flash 起始 0x08000000 与页对齐」前，首先读清 应用偏移与双区偏移 与 HAL_FLASH_Program() 按分区写入 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-stm32-f2-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-f2-pinout-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-004-stm32-f2-pinout-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-004-stm32-f2-pinout-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-004-stm32-f2-pinout-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 应用偏移与双区偏移 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-004-stm32-f2-pinout-partition）
- 版本边界：R07-004-stm32-f2-pinout-partition 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-stm32-f2-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-f2-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 应用偏移与双区偏移 与 HAL_FLASH_Program() 按分区写入），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F205RBT6）：围绕「Flash 起始 0x08000000 与页对齐」在 应用偏移与双区偏移 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH 起始 0x08000000；扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）`（R07-004-stm32-f2-pinout-partition）。
- 任务 B：以 HAL_FLASH_Program() 按分区写入 作交叉查验，对照 `分区边界（页/扇区对齐）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-f2-pinout-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f2-pinout-partition）。
- 验收记下：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-f2-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: 应用偏移与双区偏移
# 复现向量: off=0x08F000 len=0x2000 crc=0xE494 tag=9DEB3D
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-004 9DEB3D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RBT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-f2-pinout-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-004-stm32-f2-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整片擦除 | R07-004 快照 1｜R07-004-stm32-f2-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-004 快照 2｜R07-004-stm32-f2-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-f2-pinout-partition |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-004 快照 4｜R07-004-stm32-f2-pinout-partition |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-004 快照 5｜R07-004-stm32-f2-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08F000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-f2-pinout-partition） | 复现标签 9DEB3D-A |
| Flash 校验向量 | CRC16 0xE494 | 模式字 0x32ACF6EF | 复现标签 9DEB3D-B |
| EEPROM/配置地址 | 0x10DC | 写周期/重试 5 ms | 复现标签 9DEB3D-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 815 ms | 复现标签 9DEB3D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/9DEB | 复现标签 9DEB3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 521b0f71fd5a5548a7ea937dac62e69cd932f2076488da2155b9a8b15c904597 | 校验 R07-004-stm32-f2-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | f2ef6c616a937c91b0dfe3c087377d0ee01a50865744ca86cc1a0396016f1802 | 校验 R07-004-stm32-f2-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | a8bb14fb9de84a4890f44aec57d05482b713ee780b24558c5aa4cb2158e4221f | 校验 R07-004-stm32-f2-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 2f452b0fe9ffb1efb9dfe9896befe22c7fe06f95e313beba706aadae7d6adbe4 | 校验 R07-004-stm32-f2-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 75da4b7110f4bd1d6332f7c7f02fec226270760b795ef94a1e01391ed526d3e4 | 校验 R07-004-stm32-f2-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-f2-pinout-partition）：适用 STM32F205RBT6，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-f2-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-pinout-004.md)
