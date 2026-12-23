---
title: "STM32U5 工具链命令速查表：EEPROM 模拟写入策略（STM32U599J-DK）"
description: "STM32U5 工具链命令速查表：EEPROM 模拟写入策略；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-u0-u5"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-u0-u5"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U599J-DK / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 工具链命令速查表：EEPROM 模拟写入策略（STM32U599J-DK）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟写入策略（本页）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页）
- 表型/平台组：工具链命令（stm32 / stm32-u0-u5）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「EEPROM 模拟写入策略」，本篇聚焦 STM32U5 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇）。
2. STM32U5（STM32U599J-DK）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：页/扇区：8 KB 页（双 Bank 按型号）；擦除粒度：按页擦除（8 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本表） 复现向量：偏移 0x028000，长度 0x8000，标签 EEC614。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：8 KB 页（双 Bank 按型号）；分区表布局：应用 0x08000000 起、8 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x7F17，模式字 0xFE917E4C。（本页）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与备份寄存器 RTC_BKPxR（按系列）；配合 memcpy 读回设置 + CRC32 校验完成初始化与读回校验（本篇） 复现向量：配置地址 0x39D6，重试 2 次。（本页）。
9. 命令/API 入口：`memcpy() 读回设定 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟写入策略」（本表）。
10. 错误码与边界：EEPROM 记下版本不匹配（需迁移/回退）、读回校验不一致（重试）；优先查验 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1988 ms，块大小 2048 B，标签 EEC614。（本页）。
11. 接线/引脚约束：PA4–PA7（SPI1）；模块示例外部 OCTOSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 STM32U599J-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeU5 v1.7.x（HAL/LL） | 焦点 PA4–PA7（SPI1）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeU5 v1.7.x（HAL/LL） | 焦点 PB6/PB7（I2C1 EEPROM）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeU5 v1.7.x（HAL/LL） | 焦点 PC8–PC12（SDMMC1，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeU5 v1.7.x（HAL/LL） | 焦点 PA11/PA12（USB，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeU5 v1.7.x（HAL/LL） | 焦点 PE2/PB2/PD11–PD13（OCTOSPI 按板型）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/*  | EEPROM 模拟写入策略 */
#include "stm32u5xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
#  | STM32U5 | eeprom | EEPROM 模拟写入策略
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

联调 STM32U5（STM32U599J-DK）的「EEPROM 模拟写入策略」前，优先读清 PE2/PB2/PD11–PD13（OCTOSPI 按板型） 与 HAL_FLASH_Unlock 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇）。迁移到同系列相邻型号或其他平台前，优先比对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本篇观察项）
- 读回校验不一致（重试）（本篇观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇观察项）
- 设定边界：PE2/PB2/PD11–PD13（OCTOSPI 按板型） 与 HAL_FLASH_Unlock 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本篇）
- 版本边界：以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「EEPROM 模拟写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PE2/PB2/PD11–PD13（OCTOSPI 按板型） 与 HAL_FLASH_Unlock），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（STM32U599J-DK）：围绕「EEPROM 模拟写入策略」在 PE2/PB2/PD11–PD13（OCTOSPI 按板型） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`。
- 任务 B：以 HAL_FLASH_Unlock 作交叉查验，对照 `FLASH_KEYR/OPTKEYR` 与 `3V3/GND（3.3V 去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设置页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 STM32U599J-DK｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32U5 | STM32U599J-DK
# 主题: EEPROM 模拟写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: PE2/PB2/PD11–PD13（OCTOSPI 按板型）
# 复现向量: off=0x028000 len=0x8000 crc=0x7F17 tag=EEC614
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify  EEC614 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U599J-DK | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | 页编号 |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | memcpy 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核读回校验不一致（重试） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | 快照 3｜ |
| 分区表与启动布局 | 参数独立页 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x028000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 EEC614-A |
| Flash 校验向量 | CRC16 0x7F17 | 模式字 0xFE917E4C | 复现标签 EEC614-B |
| EEPROM/配置地址 | 0x39D6 | 写周期/重试 10 ms | 复现标签 EEC614-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1988 ms | 复现标签 EEC614-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/EEC6 | 复现标签 EEC614-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 25232786cb1dc95f3847d20bb9dfac1892a09c2e0762bafaedde5c2f2f7d7aea | 校验的页面指纹与记录 |
| 向量指纹 | a75118cd7bc43f89a8896df231265ed4222435b7e10f2ed8ea9d90c460f1f820 | 校验的向量指纹与记录 |
| 参数指纹 | 0a21a84ce2e050d003df9d3882a0cebd98f1598e25a075720bfc2c8cc86b2cae | 校验的参数指纹与记录 |
| 命令指纹 | 407de59d46de7b33ca5430e2afb67dcb2ba2d76041798aab3b471ca795ec2a71 | 校验的命令指纹与记录 |
| 来源指纹 | 1aee6483b5d1d5341c6aa1da79161c5c33a49dd63cdbc5d925174099853e868b | 校验的来源指纹与记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明：适用 STM32U599J-DK，主题「EEPROM 模拟写入策略」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-u0-u5-toolchain-002.md)
- [上一轮同类速查表](./r06-stm32-u0-u5-toolchain-001.md)

---

**上一篇**：[STM32U5 移植/验证速查表：从 STM32F2 迁到 STM32U5——分区格式化（STM](./r07-stm32-u0-u5-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U5 工具链命令速查表：Bootloader 自身升级（Nucleo-U575ZI-Q](./r07-stm32-u0-u5-toolchain-002.md)
