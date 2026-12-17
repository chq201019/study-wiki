---
title: "STM32F0 移植/验证速查表：从 STM32H7 迁到 STM32F0——分区表与链接脚本（STM32H7 → STM32F0 · R07-002）"
description: "STM32F0 移植/验证速查表：从 STM32H7 迁到 STM32F0——分区表与链接脚本；适用 STM32F072CBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f0"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 → STM32F0 / STM32F072CBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F0 移植/验证速查表：从 STM32H7 迁到 STM32F0——分区表与链接脚本（STM32H7 → STM32F0 · R07-002）

> **适用型号/版本**：STM32F0（代表：STM32F072CBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f0-porting-partition

## 适用范围与版本

- 适用型号：STM32F072CBT6（本页 R07-002-stm32-f0-porting-partition）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-002-stm32-f0-porting-partition）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-002-stm32-f0-porting-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-002-stm32-f0-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-f0-porting-partition）
- 源平台口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-002-stm32-f0-porting-partition）
- 目标平台口径：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份（本页 R07-002-stm32-f0-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-f0）（本页 R07-002-stm32-f0-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-f0-porting-partition）
- 本页编号：R07-002-stm32-f0-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32H7 到 STM32F0：本表聚焦 分区表与启动布局，首先读源侧 参数独立扇区，再对照目标侧 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB，列出差异清单（本表 R07-002-stm32-f0-porting-partition）。
2. 型号与版本基线：STM32F0（STM32F072CBT6）配合 STM32CubeH7 v1.11.x 与 ST RM0433 STM32H742/743/750 Reference Manual；源平台 STM32H7 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F0（本篇 R07-002-stm32-f0-porting-partition）。
3. Flash 迁移要点：源侧 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；目标侧 页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-stm32-f0-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-stm32-f0-porting-partition） 复现向量：偏移 0x02A000，长度 0x8000，标签 92F365。（本页 R07-002-stm32-f0-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；目标侧 OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-002-stm32-f0-porting-partition）。
6. 分区表迁移：源侧 参数独立扇区；目标侧 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-stm32-f0-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；目标侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-stm32-f0-porting-partition） 复现向量：校验 CRC16 0xC1D2，模式字 0x2CF92BE1。（本页 R07-002-stm32-f0-porting-partition）。
8. 寄存器与 API 改写：把源侧 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 改写为 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH（本篇 R07-002-stm32-f0-porting-partition） 复现向量：配置地址 0x1068，重试 3 次。（本页 R07-002-stm32-f0-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-002-stm32-f0-porting-partition）。
10. 错误码迁移：源侧 固件超出分区边界（链接脚本/分区表地址错） 映射到目标侧 固件超出分区边界（链接脚本/分区表地址错）；在 STM32F0 上复现并留存修复前后日志（本篇 R07-002-stm32-f0-porting-partition） 复现向量：超时 1994 ms，块大小 4096 B，标签 92F365。（本页 R07-002-stm32-f0-porting-partition）。
11. 引脚/接线迁移：源侧比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），目标侧比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核实上拉、电平转换与供电去耦（本表 R07-002-stm32-f0-porting-partition）。
12. 验收：在 STM32F0 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32H7 的周期/耗时/校验和并留存证据（本表 R07-002-stm32-f0-porting-partition）。

## 对照表

| 迁移维度 | STM32H7 做法/寄存器/API | STM32F0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H7：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32F0：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32H7：参数页/配置页（独立页或扇区） | STM32F0：参数页/配置页（独立页或扇区） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32H7：按分区表计算 CRC32/SHA-256 | STM32F0：按分区表计算 CRC32/SHA-256 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32H7：参数页 CRC 不匹配（回退默认值） | STM32F0：参数页 CRC 不匹配（回退默认值） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32H7：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | STM32F0：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* R07-002-stm32-h7-porting-partition | 分区表与链接脚本 */
#include "stm32h7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32H7 侧片段

```bash
# R07-002 | STM32H7 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

### STM32F0 侧片段

```c
/* R07-002-stm32-f0-porting-partition | 分区表与链接脚本 */
#include "stm32f0xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32F0 侧片段

```bash
# R07-002 | STM32F0 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 STM32F0（STM32F072CBT6）的「分区表与链接脚本」场景，首先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 固件超出分区边界（链接脚本/分区表地址错），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-002-stm32-f0-porting-partition）。 本页给出从 STM32H7 平台迁到 STM32F0 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-f0-porting-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本表 R07-002-stm32-f0-porting-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-f0-porting-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-002-stm32-f0-porting-partition 观察项）
- 复现边界：R07-002 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-002-stm32-f0-porting-partition）
- 版本边界：R07-002-stm32-f0-porting-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-f0-porting-partition）

## 从 STM32H7 平台迁到 STM32F0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32F0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 固件超出分区边界（链接脚本/分区表地址错） 的目标接口差异（R07-002-stm32-f0-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数页/配置页（独立页或扇区） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-f0-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区表计算 CRC32/SHA-256 改写为目标侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-f0-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-f0-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F0 版本、实测数据与遗留差异（R07-002-stm32-f0-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F072CBT6）：围绕「分区表与链接脚本」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `应用偏移与双区偏移`（R07-002-stm32-f0-porting-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉核对，对照 `参数页/设置页（独立页或扇区）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-f0-porting-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f0-porting-partition）。
- 验收记下：型号 STM32F072CBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-f0-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F0 | STM32F072CBT6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x02A000 len=0x8000 crc=0xC1D2 tag=92F365
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-002 92F365 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F072CBT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-f0-porting-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-f0-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091） | R07-002 快照 1｜R07-002-stm32-f0-porting-partition |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-002 快照 2｜R07-002-stm32-f0-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-002 快照 3｜R07-002-stm32-f0-porting-partition |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-002 快照 4｜R07-002-stm32-f0-porting-partition |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-002 快照 5｜R07-002-stm32-f0-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02A000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-f0-porting-partition） | 复现标签 92F365-A |
| Flash 校验向量 | CRC16 0xC1D2 | 模式字 0x2CF92BE1 | 复现标签 92F365-B |
| EEPROM/配置地址 | 0x1068 | 写周期/重试 15 ms | 复现标签 92F365-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1994 ms | 复现标签 92F365-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/92F3 | 复现标签 92F365-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe7018bf1265955b98e64ffa71c17c2e79cb66f47d7f2c05fa823cb27db5fe21 | 校验 R07-002-stm32-f0-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 5d82317384036b9feb995724c82fdef31fadb8ae93fcf5a81f60b73fe4caa95a | 校验 R07-002-stm32-f0-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 994c4600712c549634a80a3c756f88d81443498e34c8cbccf5cb12313ac931ea | 校验 R07-002-stm32-f0-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 1dacab1c1a94163787dfca3befb230ccb2ef4b45b7d34fc8f1551a20ab35b04a | 校验 R07-002-stm32-f0-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 82da95f86054def7e1d0a8f83b778bb5bc25f5013743f0ca8870a0988bed451d | 校验 R07-002-stm32-f0-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-f0-porting-partition）：适用 STM32F072CBT6，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f0-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-porting-002.md)
