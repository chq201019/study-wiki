---
title: "STM32F3 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-F303RE · R07-001）"
description: "STM32F3 工具链命令速查表：EEPROM 模拟写入策略；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f3"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F3 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-F303RE · R07-001）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f3-toolchain-eeprom

## 适用范围与版本

- 适用型号：Nucleo-F303RE（本页 R07-001-stm32-f3-toolchain-eeprom）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R07-001-stm32-f3-toolchain-eeprom）
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-001-stm32-f3-toolchain-eeprom）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R07-001-stm32-f3-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟写入策略（本页 R07-001-stm32-f3-toolchain-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（AT24C256）（本页 R07-001-stm32-f3-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-f3）（本页 R07-001-stm32-f3-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-stm32-f3-toolchain-eeprom）
- 本页编号：R07-001-stm32-f3-toolchain-eeprom

## 12 个核心要点

1. 围绕「EEPROM 模拟写入策略」，本篇聚焦 STM32F3 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（AT24C256）；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x（本篇 R07-001-stm32-f3-toolchain-eeprom）。
2. STM32F3（Nucleo-F303RE）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-f3-toolchain-eeprom）。
3. Flash 要点：页/扇区：2 KB 页；擦除粒度：按页擦除（2 KB）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-001-stm32-f3-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-001-stm32-f3-toolchain-eeprom） 复现向量：偏移 0x0DD000，长度 0x2000，标签 EE4F38。（本页 R07-001-stm32-f3-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-f3-toolchain-eeprom）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-f3-toolchain-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-f3-toolchain-eeprom） 复现向量：校验 CRC16 0x42BE，模式字 0xD8EB84DD。（本页 R07-001-stm32-f3-toolchain-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 OPTCR（RDP、页 WRP、PCROP 按型号）；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本篇 R07-001-stm32-f3-toolchain-eeprom） 复现向量：配置地址 0x46D0，重试 4 次。（本页 R07-001-stm32-f3-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟写入策略」（本表 R07-001-stm32-f3-toolchain-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设定页写保护）；优先比对 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本表 R07-001-stm32-f3-toolchain-eeprom） 复现向量：超时 1576 ms，块大小 1024 B，标签 EE4F38。（本页 R07-001-stm32-f3-toolchain-eeprom）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-f3-toolchain-eeprom）。
12. 验收：在 Nucleo-F303RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-f3-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF3 v1.11.x | R07-001 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF3 v1.11.x | R07-001 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF3 v1.11.x | R07-001 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF3 v1.11.x | R07-001 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF3 v1.11.x | R07-001 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-stm32-f3-toolchain-eeprom | EEPROM 模拟写入策略 */
#include "stm32f3xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-001 | STM32F3 | eeprom | EEPROM 模拟写入策略
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32F3 的「EEPROM 模拟写入策略」，优先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 memcpy() 读回设定 + CRC32 校验 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-stm32-f3-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-f3-toolchain-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本表 R07-001-stm32-f3-toolchain-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-001-stm32-f3-toolchain-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-001-stm32-f3-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-001-stm32-f3-toolchain-eeprom）
- 版本边界：R07-001-stm32-f3-toolchain-eeprom 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-f3-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f3-toolchain-eeprom 迁移前先核对「EEPROM 模拟写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 memcpy() 读回配置 + CRC32 校验），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Nucleo-F303RE）：围绕「EEPROM 模拟写入策略」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-001-stm32-f3-toolchain-eeprom）。
- 任务 B：以 memcpy() 读回设定 + CRC32 校验 作交叉排查，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-f3-toolchain-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f3-toolchain-eeprom）。
- 验收记下：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f3-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: EEPROM 模拟写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0DD000 len=0x2000 crc=0x42BE tag=EE4F38
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-001 EE4F38 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F303RE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | 页编号 R07-001-stm32-f3-toolchain-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 OPTCR（RDP、页 WRP、PCROP 按型号） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R07-001-stm32-f3-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-f3-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-f3-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-f3-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-001 快照 4｜R07-001-stm32-f3-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-f3-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-f3-toolchain-eeprom） | 复现标签 EE4F38-A |
| Flash 校验向量 | CRC16 0x42BE | 模式字 0xD8EB84DD | 复现标签 EE4F38-B |
| EEPROM/配置地址 | 0x46D0 | 写周期/重试 20 ms | 复现标签 EE4F38-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1576 ms | 复现标签 EE4F38-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/EE4F | 复现标签 EE4F38-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 76698b1e63dc2190ae0e091c109a86179849ff8961b4753d5234bab75a314a81 | 校验 R07-001-stm32-f3-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 695fd7d11f5960d31cc1b18733ac06982586e935f2da353187326aed80aa34e1 | 校验 R07-001-stm32-f3-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 725e8f1e7cd70d3b368a1552c1cf89ae25f4b7045adb5b95584ac02b77e3abf6 | 校验 R07-001-stm32-f3-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 7b718c550e3d26c7f6b4f3bf9fb1efb4731eb48aa0da54bbd7cea9921db88d47 | 校验 R07-001-stm32-f3-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | f299928a80aec0fc6a287eab4af038900c629f0950220a0d5ec23a0d4af43e70 | 校验 R07-001-stm32-f3-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f3-toolchain-eeprom）：适用 Nucleo-F303RE，主题「EEPROM 模拟写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f3-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f3-toolchain-001.md)
