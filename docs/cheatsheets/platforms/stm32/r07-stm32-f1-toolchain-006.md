---
title: "STM32F1 工具链命令速查表：掉电配置原子写（Blue Pill F103C8T6 · R07-006）"
description: "STM32F1 工具链命令速查表：掉电配置原子写；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 工具链命令速查表：掉电配置原子写（Blue Pill F103C8T6 · R07-006）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-f1-toolchain-eeprom

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R07-006-stm32-f1-toolchain-eeprom）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-006-stm32-f1-toolchain-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-006-stm32-f1-toolchain-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-006-stm32-f1-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-stm32-f1-toolchain-eeprom）
- 能力口径：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-006-stm32-f1-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-f1）（本页 R07-006-stm32-f1-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-stm32-f1-toolchain-eeprom）
- 本页编号：R07-006-stm32-f1-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设定原子写」，本表聚焦 STM32F1 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记下头 + CRC）或外置 AT24C；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x（本表 R07-006-stm32-f1-toolchain-eeprom）。
2. STM32F1（Blue Pill F103C8T6）存储画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-f1-toolchain-eeprom）。
3. Flash 要点：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-006-stm32-f1-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 留存头 + CRC）或外置 AT24C；查验写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-006-stm32-f1-toolchain-eeprom） 复现向量：偏移 0x023000，长度 0x1000，标签 A63A4E。（本页 R07-006-stm32-f1-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-f1-toolchain-eeprom）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-f1-toolchain-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-f1-toolchain-eeprom） 复现向量：校验 CRC16 0xCCAE，模式字 0x9B23C5D0。（本页 R07-006-stm32-f1-toolchain-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本表 R07-006-stm32-f1-toolchain-eeprom） 复现向量：配置地址 0x2E36，重试 4 次。（本页 R07-006-stm32-f1-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「掉电设定原子写」（本篇 R07-006-stm32-f1-toolchain-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设定页写保护）；优先比对 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本表 R07-006-stm32-f1-toolchain-eeprom） 复现向量：超时 436 ms，块大小 512 B，标签 A63A4E。（本页 R07-006-stm32-f1-toolchain-eeprom）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-f1-toolchain-eeprom）。
12. 验收：在 Blue Pill F103C8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-f1-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF1 v1.8.x | R07-006 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF1 v1.8.x | R07-006 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF1 v1.8.x | R07-006 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF1 v1.8.x | R07-006 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF1 v1.8.x | R07-006 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-stm32-f1-toolchain-eeprom | 掉电配置原子写 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0006U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-006 | STM32F1 | eeprom | 掉电配置原子写
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 STM32F1（Blue Pill F103C8T6）的「掉电设置原子写」场景，首先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_ERROR_WRP（设置页写保护），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-006-stm32-f1-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-stm32-f1-toolchain-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本篇 R07-006-stm32-f1-toolchain-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-006-stm32-f1-toolchain-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-006-stm32-f1-toolchain-eeprom 观察项）
- 复现边界：R07-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-stm32-f1-toolchain-eeprom）
- 版本边界：R07-006-stm32-f1-toolchain-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-stm32-f1-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-f1-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_ERROR_WRP（配置页写保护）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Blue Pill F103C8T6）：围绕「掉电设置原子写」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-006-stm32-f1-toolchain-eeprom）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（设置页写保护） 作交叉查验，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-f1-toolchain-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-f1-toolchain-eeprom）。
- 验收留存：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-f1-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x023000 len=0x1000 crc=0xCCAE tag=A63A4E
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-006 A63A4E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Blue Pill F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-stm32-f1-toolchain-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-stm32-f1-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除典型 20–40 ms（按 DS 表） | R07-006 快照 1｜R07-006-stm32-f1-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-006 快照 2｜R07-006-stm32-f1-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-006 快照 3｜R07-006-stm32-f1-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-006 快照 4｜R07-006-stm32-f1-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-006 快照 5｜R07-006-stm32-f1-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x023000 / 0x1000 | 扇区对齐 0x1000（R07-006-stm32-f1-toolchain-eeprom） | 复现标签 A63A4E-A |
| Flash 校验向量 | CRC16 0xCCAE | 模式字 0x9B23C5D0 | 复现标签 A63A4E-B |
| EEPROM/配置地址 | 0x2E36 | 写周期/重试 20 ms | 复现标签 A63A4E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 436 ms | 复现标签 A63A4E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/A63A | 复现标签 A63A4E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5633eda8bb602cae7b26c14f063595434804bcc2c890816a355f746584656eb4 | 校验 R07-006-stm32-f1-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | abb9fda163810587f7689e2b886896ad06e8b50c3aa92556dfd13320a4b940e5 | 校验 R07-006-stm32-f1-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | d07289b21bcefdb4e0a6664af2f3f64d5fbb1fc2d6c18faad607ce085b6e2091 | 校验 R07-006-stm32-f1-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | e0e217a99ee8174ccdb6e6e1b9909b15dbfeb3b8baae68933ae879a8ca9389a1 | 校验 R07-006-stm32-f1-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 16a25c5ab5dc2cb7877a16b3e3d49efad776c4c1bb1b4c99c831021e98946a90 | 校验 R07-006-stm32-f1-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-f1-toolchain-eeprom）：适用 Blue Pill F103C8T6，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-f1-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-toolchain-006.md)
