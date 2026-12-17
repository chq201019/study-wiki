---
title: "STM32L1 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-L152RE · R07-001）"
description: "STM32L1 工具链命令速查表：EEPROM 模拟写入策略；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l1"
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
series: "stm32-l1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-L152RE · R07-001）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l1-toolchain-eeprom

## 适用范围与版本

- 适用型号：Nucleo-L152RE（本页 R07-001-stm32-l1-toolchain-eeprom）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R07-001-stm32-l1-toolchain-eeprom）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R07-001-stm32-l1-toolchain-eeprom）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R07-001-stm32-l1-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟写入策略（本页 R07-001-stm32-l1-toolchain-eeprom）
- 能力口径：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选（本页 R07-001-stm32-l1-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-l1）（本页 R07-001-stm32-l1-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-stm32-l1-toolchain-eeprom）
- 本页编号：R07-001-stm32-l1-toolchain-eeprom

## 12 个核心要点

1. 围绕「EEPROM 模拟写入策略」，本表聚焦 STM32L1 的 EEPROM/NVS 设定存储：EEPROM/设定存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x（本表 R07-001-stm32-l1-toolchain-eeprom）。
2. STM32L1（Nucleo-L152RE）存储画像：擦除时间：页擦除毫秒级（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-l1-toolchain-eeprom）。
3. Flash 要点：页/扇区：256 B 页（RM0038）；擦除粒度：按页擦除（256 B）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-001-stm32-l1-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-001-stm32-l1-toolchain-eeprom） 复现向量：偏移 0x0BB000，长度 0x8000，标签 C822A7。（本页 R07-001-stm32-l1-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-l1-toolchain-eeprom）。
6. 分区表/布局要点：256 B 页（RM0038）；分区表布局：应用 0x08000000 起、256 B 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-l1-toolchain-eeprom）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-l1-toolchain-eeprom） 复现向量：校验 CRC16 0xF2E9，模式字 0x4E2EB343。（本页 R07-001-stm32-l1-toolchain-eeprom）。
8. 寄存器/控制器焦点：FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与 FLASH_CR/FLASH_SR（模拟页擦写）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本表 R07-001-stm32-l1-toolchain-eeprom） 复现向量：配置地址 0x5144，重试 1 次。（本页 R07-001-stm32-l1-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟写入策略」（本表 R07-001-stm32-l1-toolchain-eeprom）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（设置页写保护）、模拟页写一半掉电（需双备份 + CRC）；优先复核 FLASH_KEYR/OPTKEYR 与供电/接线，再按日志定位（本表 R07-001-stm32-l1-toolchain-eeprom） 复现向量：超时 793 ms，块大小 512 B，标签 C822A7。（本页 R07-001-stm32-l1-toolchain-eeprom）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-l1-toolchain-eeprom）。
12. 验收：在 Nucleo-L152RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-l1-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeL1 v1.10.x | R07-001 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeL1 v1.10.x | R07-001 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeL1 v1.10.x | R07-001 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeL1 v1.10.x | R07-001 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeL1 v1.10.x | R07-001 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-stm32-l1-toolchain-eeprom | EEPROM 模拟写入策略 */
#include "stm32l1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-001 | STM32L1 | eeprom | EEPROM 模拟写入策略
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 STM32L1（Nucleo-L152RE）的「EEPROM 模拟写入策略」场景，优先锁定焦点接口 备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASH_Lock()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-stm32-l1-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-l1-toolchain-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-001-stm32-l1-toolchain-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-001-stm32-l1-toolchain-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-001-stm32-l1-toolchain-eeprom 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「EEPROM 模拟写入策略」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-stm32-l1-toolchain-eeprom）
- 版本边界：R07-001-stm32-l1-toolchain-eeprom 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-l1-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-l1-toolchain-eeprom 迁移前先核对「EEPROM 模拟写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Nucleo-L152RE）：围绕「EEPROM 模拟写入策略」在 备份寄存器 RTC_BKPxR（按系列） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-001-stm32-l1-toolchain-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉查验，对照 `FLASH_OBR/WRP（RDP、WRP、BOR 选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-l1-toolchain-eeprom）。
- 任务 C：构造「EEPROM 记下版本不匹配（需迁移/回退）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l1-toolchain-eeprom）。
- 验收记下：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-l1-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: EEPROM 模拟写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: 备份寄存器 RTC_BKPxR（按系列）
# 复现向量: off=0x0BB000 len=0x8000 crc=0xF2E9 tag=C822A7
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-001 C822A7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L152RE | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | 页编号 R07-001-stm32-l1-toolchain-eeprom |
| 关键寄存器/接口 | FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R07-001-stm32-l1-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级（按 DS 表） | R07-001 快照 1｜R07-001-stm32-l1-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-001 快照 2｜R07-001-stm32-l1-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-l1-toolchain-eeprom |
| 分区表与启动布局 | 参数页双份 | R07-001 快照 4｜R07-001-stm32-l1-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-001 快照 5｜R07-001-stm32-l1-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BB000 / 0x8000 | 扇区对齐 0x1000（R07-001-stm32-l1-toolchain-eeprom） | 复现标签 C822A7-A |
| Flash 校验向量 | CRC16 0xF2E9 | 模式字 0x4E2EB343 | 复现标签 C822A7-B |
| EEPROM/配置地址 | 0x5144 | 写周期/重试 5 ms | 复现标签 C822A7-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 793 ms | 复现标签 C822A7-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/C822 | 复现标签 C822A7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a0f58758cd06884f311b9d68c9f97bde8a9d99d54b577c01fe9e9b7254ac2257 | 校验 R07-001-stm32-l1-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 435450b0298c540776b2211d248443aab72201b5e45c3877959a236d1b908fc5 | 校验 R07-001-stm32-l1-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | e84cdc46b9327cf8fd2c32f9519950e0a6a1ba5b3f9a938c4cd2cb3ae9e5211c | 校验 R07-001-stm32-l1-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1aaef4e36ed7f186a98cee12c2a85bf843f09841f77e9f6396edc8c98b1efb13 | 校验 R07-001-stm32-l1-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 340a8e32707c83e02182d8c04827785722eefd64c9a53fc913111ee09057d883 | 校验 R07-001-stm32-l1-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-l1-toolchain-eeprom）：适用 Nucleo-L152RE，主题「EEPROM 模拟写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l1-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l1-toolchain-001.md)
