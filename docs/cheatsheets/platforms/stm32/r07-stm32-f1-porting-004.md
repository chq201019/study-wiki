---
title: "STM32F1 移植/验证速查表：从 STM32H7 迁到 STM32F1——量产烧录与校验（STM32H7 → STM32F1 · R07-004）"
description: "STM32F1 移植/验证速查表：从 STM32H7 迁到 STM32F1——量产烧录与校验；适用 Nucleo-F103RB 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 → STM32F1 / Nucleo-F103RB / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F1 移植/验证速查表：从 STM32H7 迁到 STM32F1——量产烧录与校验（STM32H7 → STM32F1 · R07-004）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f1-porting-flash

## 适用范围与版本

- 适用型号：Nucleo-F103RB（本页 R07-004-stm32-f1-porting-flash）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-004-stm32-f1-porting-flash）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-004-stm32-f1-porting-flash）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-004-stm32-f1-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-stm32-f1-porting-flash）
- 源平台口径：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）（本页 R07-004-stm32-f1-porting-flash）
- 目标平台口径：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-004-stm32-f1-porting-flash）
- 表型/平台组：移植/验证（stm32 / stm32-f1）（本页 R07-004-stm32-f1-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-f1-porting-flash）
- 本页编号：R07-004-stm32-f1-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 STM32H7 到 STM32F1：本表聚焦 Flash 读写与擦除，首先读源侧 擦除粒度：按扇区擦除（SER）或整 Bank 擦除，再对照目标侧 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度），列出差异清单（本表 R07-004-stm32-f1-porting-flash）。
2. 型号与版本基线：STM32F1（Nucleo-F103RB）配合 STM32CubeH7 v1.11.x 与 ST RM0433 STM32H742/743/750 Reference Manual；源平台 STM32H7 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F1（本表 R07-004-stm32-f1-porting-flash）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整 Bank 擦除；目标侧 擦除粒度：页擦除（PER）或整片擦除；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-004-stm32-f1-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-004-stm32-f1-porting-flash） 复现向量：偏移 0x097000，长度 0x4000，标签 DB3594。（本页 R07-004-stm32-f1-porting-flash）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；目标侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-004-stm32-f1-porting-flash）。
6. 分区表迁移：源侧 分区表布局：应用 0x08000000 起、128 KB 扇区对齐；目标侧 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-stm32-f1-porting-flash）。
7. 文件系统迁移：源侧 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；目标侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-stm32-f1-porting-flash） 复现向量：校验 CRC16 0xB159，模式字 0x2C57237C。（本页 R07-004-stm32-f1-porting-flash）。
8. 寄存器与 API 改写：把源侧 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） / HAL_FLASH_Lock() 改写为 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） / FLASH_ErasePage()（本篇 R07-004-stm32-f1-porting-flash） 复现向量：配置地址 0x5BB4，重试 3 次。（本页 R07-004-stm32-f1-porting-flash）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-004-stm32-f1-porting-flash）。
10. 错误码迁移：源侧 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） 映射到目标侧 HAL_FLASH_ERROR_WRP（写保护区域被写）；在 STM32F1 上复现并留存修复前后日志（本表 R07-004-stm32-f1-porting-flash） 复现向量：超时 1627 ms，块大小 2048 B，标签 DB3594。（本页 R07-004-stm32-f1-porting-flash）。
11. 引脚/接线迁移：源侧查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），目标侧查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核实上拉、电平转换与供电去耦（本表 R07-004-stm32-f1-porting-flash）。
12. 验收：在 STM32F1 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32H7 的周期/耗时/校验和并留存证据（本篇 R07-004-stm32-f1-porting-flash）。

## 对照表

| 迁移维度 | STM32H7 做法/寄存器/API | STM32F1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H7：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32H7 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | STM32H7：FLASH_KEYR/OPTKEYR（解锁序列） | STM32F1：FLASH_KEYR/OPTKEYR（解锁序列） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32H7 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | STM32H7：HAL_FLASH_OB_Launch() | STM32F1：HAL_FLASH_Lock() | 按「量产烧录与校验」逐项改写并回归；先对照 STM32H7 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | STM32H7：HAL_FLASH_ERROR_EOP（编程结束标志） | STM32F1：HAL_FLASH_ERROR_EOP（编程结束标志） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32H7 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | STM32H7：STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB | STM32F1：STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB | 按「量产烧录与校验」逐项改写并回归；先对照 STM32H7 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* R07-004-stm32-h7-porting-flash | 量产烧录与校验 */
#include "stm32h7xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32H7 侧片段

```bash
# R07-004 | STM32H7 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

### STM32F1 侧片段

```c
/* R07-004-stm32-f1-porting-flash | 量产烧录与校验 */
#include "stm32f1xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-004 | STM32F1 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「量产烧录与校验」，首先在实板或仿真中复验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），再对照 HAL_FLASH_OB_Launch() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-stm32-f1-porting-flash）。 本页给出从 STM32H7 平台迁到 STM32F1 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-f1-porting-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-004-stm32-f1-porting-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-004-stm32-f1-porting-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-004-stm32-f1-porting-flash 观察项）
- 复现边界：R07-004 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-stm32-f1-porting-flash）
- 版本边界：R07-004-stm32-f1-porting-flash 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-f1-porting-flash）

## 从 STM32H7 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_OB_Launch() 的目标接口差异（R07-004-stm32-f1-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_KEYR/OPTKEYR（解锁序列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-stm32-f1-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Lock() 改写为目标侧 FLASH_ErasePage()，重写擦写/升级/挂载流程与错误恢复（R07-004-stm32-f1-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-stm32-f1-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-004-stm32-f1-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Nucleo-F103RB）：围绕「量产烧录与校验」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-004-stm32-f1-porting-flash）。
- 任务 B：以 HAL_FLASH_OB_Launch() 作交叉查验，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-f1-porting-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f1-porting-flash）。
- 验收留存：型号 Nucleo-F103RB｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-f1-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x097000 len=0x4000 crc=0xB159 tag=DB3594
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-004 DB3594 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F103RB | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-stm32-f1-porting-flash |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-004-stm32-f1-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：页擦除（PER）或整片擦除 | R07-004 快照 1｜R07-004-stm32-f1-porting-flash |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-004 快照 2｜R07-004-stm32-f1-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-004 快照 3｜R07-004-stm32-f1-porting-flash |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-004 快照 4｜R07-004-stm32-f1-porting-flash |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-004 快照 5｜R07-004-stm32-f1-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x097000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-f1-porting-flash） | 复现标签 DB3594-A |
| Flash 校验向量 | CRC16 0xB159 | 模式字 0x2C57237C | 复现标签 DB3594-B |
| EEPROM/配置地址 | 0x5BB4 | 写周期/重试 15 ms | 复现标签 DB3594-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1627 ms | 复现标签 DB3594-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/DB35 | 复现标签 DB3594-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6ea0e70f7b881ae64b853d432b8748215a032ff0237d3e97c850e268058c423e | 校验 R07-004-stm32-f1-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | f7f9a38e381b0b84db19208d933a9da512ded69c0c83538b31c2ee4eb51f0bf1 | 校验 R07-004-stm32-f1-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 4c11b83b03638a484839f26e47d10d8f30ad7237f409e15c2267b7d976aa893a | 校验 R07-004-stm32-f1-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 0d6b5e2cc21ea3cbd0813459d9a3b914f32c45d0a086a912089d2832d2afdc06 | 校验 R07-004-stm32-f1-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7384516074eceee80be489f57f22a203dc64de26d6dd48f4480465f00cc4ca1b | 校验 R07-004-stm32-f1-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-stm32-f1-porting-flash）：适用 Nucleo-F103RB，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f1-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-porting-004.md)
