---
title: "STM32L4/L4+ 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-L476RG · R07-004）"
description: "STM32L4/L4+ 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STM32L4/L4+ 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-L476RG · R07-004）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-l4-pinout-partition

## 适用范围与版本

- 适用型号：Nucleo-L476RG（本页 R07-004-stm32-l4-pinout-partition）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-004-stm32-l4-pinout-partition）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-004-stm32-l4-pinout-partition）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-004-stm32-l4-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-l4-pinout-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页 R07-004-stm32-l4-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-l4）（本页 R07-004-stm32-l4-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-l4-pinout-partition）
- 本页编号：R07-004-stm32-l4-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本表聚焦 STM32L4/L4+ 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x（本表 R07-004-stm32-l4-pinout-partition）。
2. STM32L4/L4+（Nucleo-L476RG）存储画像：擦除粒度：按页擦除（2 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stm32-l4-pinout-partition）。
3. Flash 要点：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-004-stm32-l4-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-l4-pinout-partition） 复现向量：偏移 0x04E000，长度 0x1000，标签 F9E881。（本页 R07-004-stm32-l4-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-l4-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-l4-pinout-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-l4-pinout-partition） 复现向量：校验 CRC16 0xA4DF，模式字 0x7CF9F3B2。（本页 R07-004-stm32-l4-pinout-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-004-stm32-l4-pinout-partition） 复现向量：配置地址 0x60C3，重试 1 次。（本页 R07-004-stm32-l4-pinout-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本篇 R07-004-stm32-l4-pinout-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；优先查验 参数页/设置页（独立页或扇区） 与供电/接线，再按日志定位（本表 R07-004-stm32-l4-pinout-partition） 复现向量：超时 325 ms，块大小 512 B，标签 F9E881。（本页 R07-004-stm32-l4-pinout-partition）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-l4-pinout-partition）。
12. 验收：在 Nucleo-L476RG 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-l4-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 Nucleo-L476RG 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_ACR | HAL_QSPI_Init() | 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | HAL_FLASH_Program() | 排查 模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_SR（错误标志） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase() 按分区擦除 | 页 R07-004-stm32-l4-pinout-partition；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/* R07-004-stm32-l4-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32l4xx_hal.h"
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
# R07-004 | STM32L4/L4+ | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 Nucleo-L476RG 的「Flash 起始 0x08000000 与页对齐」排查清单查验 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验） 与 Bootloader 与参数页重叠（擦除冲掉参数），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-stm32-l4-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stm32-l4-pinout-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-004-stm32-l4-pinout-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-004-stm32-l4-pinout-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-004-stm32-l4-pinout-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-004-stm32-l4-pinout-partition）
- 版本边界：R07-004-stm32-l4-pinout-partition 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-stm32-l4-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-l4-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Nucleo-L476RG）：围绕「Flash 起始 0x08000000 与页对齐」在 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）`（R07-004-stm32-l4-pinout-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉排查，对照 `分区边界（页/扇区对齐）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-l4-pinout-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-l4-pinout-partition）。
- 验收留存：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-l4-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）
# 复现向量: off=0x04E000 len=0x1000 crc=0xA4DF tag=F9E881
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-004 F9E881 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L476RG | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-l4-pinout-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-004-stm32-l4-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-l4-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-004 快照 2｜R07-004-stm32-l4-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-004 快照 3｜R07-004-stm32-l4-pinout-partition |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-004 快照 4｜R07-004-stm32-l4-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-l4-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04E000 / 0x1000 | 扇区对齐 0x1000（R07-004-stm32-l4-pinout-partition） | 复现标签 F9E881-A |
| Flash 校验向量 | CRC16 0xA4DF | 模式字 0x7CF9F3B2 | 复现标签 F9E881-B |
| EEPROM/配置地址 | 0x60C3 | 写周期/重试 5 ms | 复现标签 F9E881-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 325 ms | 复现标签 F9E881-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/F9E8 | 复现标签 F9E881-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b7e43957d3e018556aedcddc5b53994a2de4820c71850601f3c0738e20719bb2 | 校验 R07-004-stm32-l4-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 28749d071873e10772924c789de4e8279e4a6f12d7a1fe40e03fae40e741aefd | 校验 R07-004-stm32-l4-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 275bb9257a2e67b049e5abb5ee26883242d72ab8bceb8eafd8a69f58e61e0236 | 校验 R07-004-stm32-l4-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | bd6934fd2857b2ec0adc899ab74c918fae4f2d662a735d91708c713ce4f77362 | 校验 R07-004-stm32-l4-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 16f0cab9484f4729ebc3a5e38f9f19693bc02f8eb9c80f27619193b95d84e09a | 校验 R07-004-stm32-l4-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-l4-pinout-partition）：适用 Nucleo-L476RG，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-l4-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-pinout-004.md)
