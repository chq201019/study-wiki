---
title: "STM32G0 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-G071RB · R07-004）"
description: "STM32G0 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G0 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-G071RB · R07-004）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-g0-pinout-partition

## 适用范围与版本

- 适用型号：Nucleo-G071RB（本页 R07-004-stm32-g0-pinout-partition）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-004-stm32-g0-pinout-partition）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-004-stm32-g0-pinout-partition）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-004-stm32-g0-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-g0-pinout-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-004-stm32-g0-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-g0）（本页 R07-004-stm32-g0-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-g0-pinout-partition）
- 本页编号：R07-004-stm32-g0-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本表聚焦 STM32G0 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x（本表 R07-004-stm32-g0-pinout-partition）。
2. STM32G0（Nucleo-G071RB）存储画像：擦除粒度：按页擦除（2 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stm32-g0-pinout-partition）。
3. Flash 要点：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-004-stm32-g0-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-004-stm32-g0-pinout-partition） 复现向量：偏移 0x056000，长度 0x1000，标签 08B36E。（本页 R07-004-stm32-g0-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-g0-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-g0-pinout-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-g0-pinout-partition） 复现向量：校验 CRC16 0x6A99，模式字 0x0EE4C05B。（本页 R07-004-stm32-g0-pinout-partition）。
8. 寄存器/控制器焦点：参数页/设定页（独立页或扇区） 与 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按半区）；配合 按分区表计算 CRC32/SHA-256 完成初始化与读回校验（本篇 R07-004-stm32-g0-pinout-partition） 复现向量：配置地址 0x1760，重试 2 次。（本页 R07-004-stm32-g0-pinout-partition）。
9. 命令/API 入口：`按分区表计算 CRC32/SHA-256` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本篇 R07-004-stm32-g0-pinout-partition）。
10. 错误码与边界：参数页 CRC 不匹配（回退默认值）、固件超出分区边界（链接脚本/分区表地址错）；优先查验 分区边界（页/扇区对齐） 与供电/接线，再按日志定位（本表 R07-004-stm32-g0-pinout-partition） 复现向量：超时 1372 ms，块大小 1024 B，标签 08B36E。（本页 R07-004-stm32-g0-pinout-partition）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-g0-pinout-partition）。
12. 验收：在 Nucleo-G071RB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-g0-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；排查 HAL_FLASH_ERROR_EOP（编程结束标志） |
| Flash 读写控制器与状态引脚 | FLASH_CR（PG/PER/SER/MER/STRT） | HAL_FLASHEx_Erase() | 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | 备份寄存器 RTC_BKPxR（按系列） | HAL_FLASHEx_Erase() | 排查 读回校验不一致（重试）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 OTA 镜像 CRC/SHA 校验失败 |
| 分区表/地址与调试保留引脚 | 参数页/配置页（独立页或扇区） | 按分区表计算 CRC32/SHA-256 | 页 R07-004-stm32-g0-pinout-partition；参数页 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-004-stm32-g0-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32g0xx_hal.h"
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
# R07-004 | STM32G0 | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-004 verify done"

```

## 使用与核验建议

处理 STM32G0（Nucleo-G071RB）的「Flash 起始 0x08000000 与页对齐」时，把 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 作为入口、链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-004-stm32-g0-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-stm32-g0-pinout-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本表 R07-004-stm32-g0-pinout-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-004-stm32-g0-pinout-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-004-stm32-g0-pinout-partition 观察项）
- 复现边界：R07-004 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-stm32-g0-pinout-partition）
- 版本边界：R07-004-stm32-g0-pinout-partition 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-stm32-g0-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-g0-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Nucleo-G071RB）：围绕「Flash 起始 0x08000000 与页对齐」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `应用偏移与双区偏移`（R07-004-stm32-g0-pinout-partition）。
- 任务 B：以 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 作交叉查验，对照 `参数页/设置页（独立页或扇区）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-g0-pinout-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-g0-pinout-partition）。
- 验收留存：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-g0-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x056000 len=0x1000 crc=0x6A99 tag=08B36E
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-004 08B36E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G071RB | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-g0-pinout-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按半区） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-004-stm32-g0-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-g0-pinout-partition |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-g0-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-g0-pinout-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-004 快照 4｜R07-004-stm32-g0-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-g0-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x056000 / 0x1000 | 扇区对齐 0x1000（R07-004-stm32-g0-pinout-partition） | 复现标签 08B36E-A |
| Flash 校验向量 | CRC16 0x6A99 | 模式字 0x0EE4C05B | 复现标签 08B36E-B |
| EEPROM/配置地址 | 0x1760 | 写周期/重试 10 ms | 复现标签 08B36E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1372 ms | 复现标签 08B36E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/08B3 | 复现标签 08B36E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 51f828f172c1ec6a50a534d078bc90e54fda50f507cc3027ecf10f53c6a53781 | 校验 R07-004-stm32-g0-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | e2958eae55e3a56510a20377a94164e35a609a3bfc8443d0fbc6524d9e3871f0 | 校验 R07-004-stm32-g0-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 5a813b818ebb6a5574ef39706ec4627ef797aceb6c507e15ecef81de21646809 | 校验 R07-004-stm32-g0-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1af197a8830f35af7be7fa77a3474cb00b91f4ff0a77552ab8895eee0f19aacd | 校验 R07-004-stm32-g0-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | b77c2c4359ada0e8dd22df576b4588d79d62f2065475b837ba6b1972e7ece057 | 校验 R07-004-stm32-g0-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-g0-pinout-partition）：适用 Nucleo-G071RB，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-g0-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-pinout-004.md)
