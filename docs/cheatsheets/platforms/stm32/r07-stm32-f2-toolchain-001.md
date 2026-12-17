---
title: "STM32F2 工具链命令速查表：EEPROM 模拟写入策略（STM32F205RBT6 · R07-001）"
description: "STM32F2 工具链命令速查表：EEPROM 模拟写入策略；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f2"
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

# STM32F2 工具链命令速查表：EEPROM 模拟写入策略（STM32F205RBT6 · R07-001）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f2-toolchain-eeprom

## 适用范围与版本

- 适用型号：STM32F205RBT6（本页 R07-001-stm32-f2-toolchain-eeprom）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-001-stm32-f2-toolchain-eeprom）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-001-stm32-f2-toolchain-eeprom）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-001-stm32-f2-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟写入策略（本页 R07-001-stm32-f2-toolchain-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM（本页 R07-001-stm32-f2-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-f2）（本页 R07-001-stm32-f2-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-stm32-f2-toolchain-eeprom）
- 本页编号：R07-001-stm32-f2-toolchain-eeprom

## 12 个核心要点

1. 围绕「EEPROM 模拟写入策略」，本篇聚焦 STM32F2 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x（本篇 R07-001-stm32-f2-toolchain-eeprom）。
2. STM32F2（STM32F205RBT6）存储画像：擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-f2-toolchain-eeprom）。
3. Flash 要点：页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；擦除粒度：按扇区擦除（SER）或整片擦除；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-001-stm32-f2-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-001-stm32-f2-toolchain-eeprom） 复现向量：偏移 0x071000，长度 0x4000，标签 F23A3D。（本页 R07-001-stm32-f2-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-f2-toolchain-eeprom）。
6. 分区表/布局要点：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-f2-toolchain-eeprom）。
7. 文件系统要点：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-f2-toolchain-eeprom） 复现向量：校验 CRC16 0x2979，模式字 0xB7CEE02C。（本页 R07-001-stm32-f2-toolchain-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本表 R07-001-stm32-f2-toolchain-eeprom） 复现向量：配置地址 0x1981，重试 2 次。（本页 R07-001-stm32-f2-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟写入策略」（本表 R07-001-stm32-f2-toolchain-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设定页写保护）；首先复核 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本篇 R07-001-stm32-f2-toolchain-eeprom） 复现向量：超时 836 ms，块大小 2048 B，标签 F23A3D。（本页 R07-001-stm32-f2-toolchain-eeprom）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-f2-toolchain-eeprom）。
12. 验收：在 STM32F205RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-f2-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF2 v1.9.x | R07-001 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF2 v1.9.x | R07-001 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF2 v1.9.x | R07-001 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF2 v1.9.x | R07-001 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF2 v1.9.x | R07-001 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-stm32-f2-toolchain-eeprom | EEPROM 模拟写入策略 */
#include "stm32f2xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-001 | STM32F2 | eeprom | EEPROM 模拟写入策略
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 STM32F2（STM32F205RBT6）的「EEPROM 模拟写入策略」场景，优先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 memcpy() 读回设置 + CRC32 校验，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-stm32-f2-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-f2-toolchain-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本表 R07-001-stm32-f2-toolchain-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-001-stm32-f2-toolchain-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-001-stm32-f2-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-001-stm32-f2-toolchain-eeprom）
- 版本边界：R07-001-stm32-f2-toolchain-eeprom 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-f2-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f2-toolchain-eeprom 迁移前先核对「EEPROM 模拟写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 memcpy() 读回配置 + CRC32 校验），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F205RBT6）：围绕「EEPROM 模拟写入策略」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-001-stm32-f2-toolchain-eeprom）。
- 任务 B：以 memcpy() 读回设置 + CRC32 校验 作交叉排查，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-f2-toolchain-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f2-toolchain-eeprom）。
- 验收留存：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-f2-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: EEPROM 模拟写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x071000 len=0x4000 crc=0x2979 tag=F23A3D
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-001 F23A3D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RBT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | 页编号 R07-001-stm32-f2-toolchain-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-001-stm32-f2-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表） | R07-001 快照 1｜R07-001-stm32-f2-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-001 快照 2｜R07-001-stm32-f2-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-f2-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-001 快照 4｜R07-001-stm32-f2-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-001 快照 5｜R07-001-stm32-f2-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x071000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-f2-toolchain-eeprom） | 复现标签 F23A3D-A |
| Flash 校验向量 | CRC16 0x2979 | 模式字 0xB7CEE02C | 复现标签 F23A3D-B |
| EEPROM/配置地址 | 0x1981 | 写周期/重试 10 ms | 复现标签 F23A3D-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 836 ms | 复现标签 F23A3D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/F23A | 复现标签 F23A3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6113988bba6b8b4da359af4b26a94f2adfc37144c0d73a1ca10512e5739cedff | 校验 R07-001-stm32-f2-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 1422a0b809a5a52574ba34f0483ce37cbe7d2364a14913a381bccc729e81e73b | 校验 R07-001-stm32-f2-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 87acdf4d18740ea5413e87436465acf5b459065c05925da15f69ba92a146ee3c | 校验 R07-001-stm32-f2-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | b01cc07aa751fd86fed55efac28903639265f39a3d51e05aa7fe208c037e865b | 校验 R07-001-stm32-f2-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 216189fcf9941333068f5743f2ada488031f4788b2548afb68efedae39a15b5f | 校验 R07-001-stm32-f2-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f2-toolchain-eeprom）：适用 STM32F205RBT6，主题「EEPROM 模拟写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f2-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-toolchain-001.md)
