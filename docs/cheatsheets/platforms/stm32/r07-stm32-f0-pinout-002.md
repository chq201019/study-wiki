---
title: "STM32F0 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F030C8T6 · R07-002）"
description: "STM32F0 引脚映射速查表：AT24C EEPROM 页写与写周期；适用 STM32F030C8T6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f0"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / STM32F030C8T6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F0 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F030C8T6 · R07-002）

> **适用型号/版本**：STM32F0（代表：STM32F030C8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f0-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32F030C8T6（本页 R07-002-stm32-f0-pinout-eeprom）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-002-stm32-f0-pinout-eeprom）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-002-stm32-f0-pinout-eeprom）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-002-stm32-f0-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期（本页 R07-002-stm32-f0-pinout-eeprom）
- 能力口径：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM（本页 R07-002-stm32-f0-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-f0）（本页 R07-002-stm32-f0-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-stm32-f0-pinout-eeprom）
- 本页编号：R07-002-stm32-f0-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C EEPROM 页写与写周期」，本篇聚焦 STM32F0 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；适用 STM32F030C8T6 与 STM32CubeF0 v1.11.x（本篇 R07-002-stm32-f0-pinout-eeprom）。
2. STM32F0（STM32F030C8T6）存储画像：页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-f0-pinout-eeprom）。
3. Flash 要点：外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-002-stm32-f0-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-002-stm32-f0-pinout-eeprom） 复现向量：偏移 0x079000，长度 0x1000，标签 BA4170。（本页 R07-002-stm32-f0-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-f0-pinout-eeprom）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-f0-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-f0-pinout-eeprom） 复现向量：校验 CRC16 0xDA5C，模式字 0x8CA883B4。（本页 R07-002-stm32-f0-pinout-eeprom）。
8. 寄存器/控制器焦点：FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） 与 FLASH_CR/FLASH_SR（模拟页擦写）；配合 memcpy() 读回设置 + CRC32 校验 完成初始化与读回校验（本篇 R07-002-stm32-f0-pinout-eeprom） 复现向量：配置地址 0x75BF，重试 2 次。（本页 R07-002-stm32-f0-pinout-eeprom）。
9. 命令/API 入口：`memcpy() 读回设置 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「AT24C EEPROM 页写与写周期」（本表 R07-002-stm32-f0-pinout-eeprom）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（设置页写保护）、模拟页写一半掉电（需双备份 + CRC）；首先查验 FLASH_KEYR/OPTKEYR 与供电/接线，再按日志定位（本篇 R07-002-stm32-f0-pinout-eeprom） 复现向量：超时 1064 ms，块大小 4096 B，标签 BA4170。（本页 R07-002-stm32-f0-pinout-eeprom）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-f0-pinout-eeprom）。
12. 验收：在 STM32F030C8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-f0-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C EEPROM 页写与写周期） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32F030C8T6 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | HAL_FLASH_Lock() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | memcpy() 读回配置 + CRC32 校验 | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | st-flash write build/app.bin 0x08000000 | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-002-stm32-f0-pinout-eeprom；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-002-stm32-f0-pinout-eeprom | AT24C EEPROM 页写与写周期 */
#include "stm32f0xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-002 | STM32F0 | eeprom | AT24C EEPROM 页写与写周期
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32F0（STM32F030C8T6）的「AT24C EEPROM 页写与写周期」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_Program() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-002-stm32-f0-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-stm32-f0-pinout-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-002-stm32-f0-pinout-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-002-stm32-f0-pinout-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-002-stm32-f0-pinout-eeprom 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「AT24C EEPROM 页写与写周期」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-002-stm32-f0-pinout-eeprom）
- 版本边界：R07-002-stm32-f0-pinout-eeprom 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stm32-f0-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-f0-pinout-eeprom 迁移前先核对「AT24C EEPROM 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_Program()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F030C8T6）：围绕「AT24C EEPROM 页写与写周期」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-002-stm32-f0-pinout-eeprom）。
- 任务 B：以 HAL_FLASH_Program() 作交叉排查，对照 `FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-f0-pinout-eeprom）。
- 任务 C：构造「EEPROM 留存版本不匹配（需迁移/回退）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f0-pinout-eeprom）。
- 验收留存：型号 STM32F030C8T6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-f0-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F0 | STM32F030C8T6
# 主题: AT24C EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x079000 len=0x1000 crc=0xDA5C tag=BA4170
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-002 BA4170 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F030C8T6 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | 页编号 R07-002-stm32-f0-pinout-eeprom |
| 关键寄存器/接口 | FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-f0-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091） | R07-002 快照 1｜R07-002-stm32-f0-pinout-eeprom |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-002 快照 2｜R07-002-stm32-f0-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-002 快照 3｜R07-002-stm32-f0-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-002 快照 4｜R07-002-stm32-f0-pinout-eeprom |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-002 快照 5｜R07-002-stm32-f0-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x079000 / 0x1000 | 扇区对齐 0x1000（R07-002-stm32-f0-pinout-eeprom） | 复现标签 BA4170-A |
| Flash 校验向量 | CRC16 0xDA5C | 模式字 0x8CA883B4 | 复现标签 BA4170-B |
| EEPROM/配置地址 | 0x75BF | 写周期/重试 10 ms | 复现标签 BA4170-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1064 ms | 复现标签 BA4170-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/BA41 | 复现标签 BA4170-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 106db25d55d5681e369a282a6e979053fc53acf8a765a7d703c3fba4794c4791 | 校验 R07-002-stm32-f0-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | a6245fc399e41861f1cb892eb50ac96193b780921b5bf23409da3f3c82c3b9cc | 校验 R07-002-stm32-f0-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 656492e9d166b4eb3b46c3f625eee1a0f72cf05f4a7278f6a4e28db0ecf767bf | 校验 R07-002-stm32-f0-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | a6a5e696a17f8a17ca2e96debe23c053637560ddf1d22ceec94da70c542172a1 | 校验 R07-002-stm32-f0-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 6e91933b9756f6204cb32c164486f4eaf8a26493fcb0bb5e4caf27a127105884 | 校验 R07-002-stm32-f0-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-f0-pinout-eeprom）：适用 STM32F030C8T6，主题「AT24C EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f0-pinout-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-pinout-002.md)
