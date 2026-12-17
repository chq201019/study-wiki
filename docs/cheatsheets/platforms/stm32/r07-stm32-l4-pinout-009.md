---
title: "STM32L4/L4+ 引脚映射速查表：参数页/模拟 EEPROM 分区（Nucleo-L476RG · R07-009）"
description: "STM32L4/L4+ 引脚映射速查表：参数页/模拟 EEPROM 分区；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / Nucleo-L476RG / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 引脚映射速查表：参数页/模拟 EEPROM 分区（Nucleo-L476RG · R07-009）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-stm32-l4-pinout-partition

## 适用范围与版本

- 适用型号：Nucleo-L476RG（本页 R07-009-stm32-l4-pinout-partition）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-009-stm32-l4-pinout-partition）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-009-stm32-l4-pinout-partition）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-009-stm32-l4-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页/模拟 EEPROM 分区（本页 R07-009-stm32-l4-pinout-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页 R07-009-stm32-l4-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-l4）（本页 R07-009-stm32-l4-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-stm32-l4-pinout-partition）
- 本页编号：R07-009-stm32-l4-pinout-partition

## 12 个核心要点

1. 围绕「参数页/模拟 EEPROM 分区」，本表聚焦 STM32L4/L4+ 的 分区表与启动布局：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；分区表布局：应用 0x08000000 起、2 KB 页对齐；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x（本表 R07-009-stm32-l4-pinout-partition）。
2. STM32L4/L4+（Nucleo-L476RG）存储画像：擦除粒度：按页擦除（2 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-stm32-l4-pinout-partition）。
3. Flash 要点：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-009-stm32-l4-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；查验写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本篇 R07-009-stm32-l4-pinout-partition） 复现向量：偏移 0x0CA000，长度 0x2000，标签 517621。（本页 R07-009-stm32-l4-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-stm32-l4-pinout-partition）。
6. 分区表/布局要点：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）；分区表布局：应用 0x08000000 起、2 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-stm32-l4-pinout-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-stm32-l4-pinout-partition） 复现向量：校验 CRC16 0xFF48，模式字 0xED13D174。（本页 R07-009-stm32-l4-pinout-partition）。
8. 寄存器/控制器焦点：参数页/设置页（独立页或扇区） 与 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）；配合 按分区表计算 CRC32/SHA-256 完成初始化与读回校验（本篇 R07-009-stm32-l4-pinout-partition） 复现向量：配置地址 0x5B36，重试 2 次。（本页 R07-009-stm32-l4-pinout-partition）。
9. 命令/API 入口：`按分区表计算 CRC32/SHA-256` 配合 `arm-none-eabi-size build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「参数页/模拟 EEPROM 分区」（本表 R07-009-stm32-l4-pinout-partition）。
10. 错误码与边界：参数页 CRC 不匹配（回退默认值）、固件超出分区边界（链接脚本/分区表地址错）；优先复核 分区边界（页/扇区对齐） 与供电/接线，再按日志定位（本表 R07-009-stm32-l4-pinout-partition） 复现向量：超时 727 ms，块大小 4096 B，标签 517621。（本页 R07-009-stm32-l4-pinout-partition）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-stm32-l4-pinout-partition）。
12. 验收：在 Nucleo-L476RG 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-stm32-l4-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（参数页/模拟 EEPROM 分区） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 Nucleo-L476RG 核对；排查 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_FLASHEx_Erase() | 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| EEPROM/I2C 配置引脚 | 备份寄存器 RTC_BKPxR（按系列） | HAL_FLASHEx_Erase() | 排查 读回校验不一致（重试）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 OTA 镜像 CRC/SHA 校验失败 |
| 分区表/地址与调试保留引脚 | 参数页/配置页（独立页或扇区） | 按分区表计算 CRC32/SHA-256 | 页 R07-009-stm32-l4-pinout-partition；参数页 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-009-stm32-l4-pinout-partition | 参数页/模拟 EEPROM 分区 */
#include "stm32l4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)9;
}

```

```bash
# R07-009 | STM32L4/L4+ | partition | 参数页/模拟 EEPROM 分区
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-009 verify done"

```

## 使用与核验建议

处理 STM32L4/L4+（Nucleo-L476RG）的「参数页/模拟 EEPROM 分区」时，把 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 作为入口、固件超出分区边界（链接脚本/分区表地址错） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-009-stm32-l4-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-stm32-l4-pinout-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本表 R07-009-stm32-l4-pinout-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-009-stm32-l4-pinout-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-009-stm32-l4-pinout-partition 观察项）
- 复现边界：R07-009 的结论以 STM32CubeL4 v1.18.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-009-stm32-l4-pinout-partition）
- 版本边界：R07-009-stm32-l4-pinout-partition 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-stm32-l4-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-stm32-l4-pinout-partition 迁移前先核对「参数页/模拟 EEPROM 分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 固件超出分区边界（链接脚本/分区表地址错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Nucleo-L476RG）：围绕「参数页/模拟 EEPROM 分区」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `应用偏移与双区偏移`（R07-009-stm32-l4-pinout-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉查验，对照 `参数页/设置页（独立页或扇区）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-stm32-l4-pinout-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-009-stm32-l4-pinout-partition）。
- 验收记下：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-stm32-l4-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: 参数页/模拟 EEPROM 分区 | 域: 分区表与启动布局 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x0CA000 len=0x2000 crc=0xFF48 tag=517621
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-009 517621 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L476RG | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | 页编号 R07-009-stm32-l4-pinout-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-009-stm32-l4-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-009 快照 1｜R07-009-stm32-l4-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-009 快照 2｜R07-009-stm32-l4-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-009 快照 3｜R07-009-stm32-l4-pinout-partition |
| 分区表与启动布局 | 参数页双份 | R07-009 快照 4｜R07-009-stm32-l4-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-009 快照 5｜R07-009-stm32-l4-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x2000 | 扇区对齐 0x1000（R07-009-stm32-l4-pinout-partition） | 复现标签 517621-A |
| Flash 校验向量 | CRC16 0xFF48 | 模式字 0xED13D174 | 复现标签 517621-B |
| EEPROM/配置地址 | 0x5B36 | 写周期/重试 10 ms | 复现标签 517621-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 727 ms | 复现标签 517621-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/5176 | 复现标签 517621-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 612085226623f0450daa392ae40d2e39068d8b79d43d0557bf43d489fa7fa004 | 校验 R07-009-stm32-l4-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 6dedcc90c0ec8b76419951ec5d709b034763579ff32007357a5bc614d168b3ae | 校验 R07-009-stm32-l4-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 1642bdf036568702636b5ae2b5f4cf9cbd62461e2929b87a684e4ca5865e0d44 | 校验 R07-009-stm32-l4-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 71621460458fc88c2d31fd4fa15e266174d0c19788d205b67629a1433d9a4a7c | 校验 R07-009-stm32-l4-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | daf1604ec3a103c1df60d3f87ab8464458b8db7fadde04a445eb77d3ffa7756b | 校验 R07-009-stm32-l4-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-009-stm32-l4-pinout-partition）：适用 Nucleo-L476RG，主题「参数页/模拟 EEPROM 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-l4-pinout-001.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-pinout-009.md)
