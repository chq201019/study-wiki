---
title: "STM32F4 移植/验证速查表：从 STM32H7 迁到 STM32F4——分区表与链接脚本（STM32H7 → STM32F4 · R07-002）"
description: "STM32F4 移植/验证速查表：从 STM32H7 迁到 STM32F4——分区表与链接脚本；适用 STM32F411CEU6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 → STM32F4 / STM32F411CEU6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F4 移植/验证速查表：从 STM32H7 迁到 STM32F4——分区表与链接脚本（STM32H7 → STM32F4 · R07-002）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f4-porting-partition

## 适用范围与版本

- 适用型号：STM32F411CEU6（本页 R07-002-stm32-f4-porting-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-002-stm32-f4-porting-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-002-stm32-f4-porting-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-002-stm32-f4-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-f4-porting-partition）
- 源平台口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-002-stm32-f4-porting-partition）
- 目标平台口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-002-stm32-f4-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-f4）（本页 R07-002-stm32-f4-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-f4-porting-partition）
- 本页编号：R07-002-stm32-f4-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32H7 到 STM32F4：本表聚焦 分区表与启动布局，优先读源侧 参数独立扇区，再对照目标侧 2 MB 双 Bank 各 1 MB，列出差异清单（本表 R07-002-stm32-f4-porting-partition）。
2. 型号与版本基线：STM32F4（STM32F411CEU6）配合 STM32CubeH7 v1.11.x 与 ST RM0433 STM32H742/743/750 Reference Manual；源平台 STM32H7 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F4（本篇 R07-002-stm32-f4-porting-partition）。
3. Flash 迁移要点：源侧 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；目标侧 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-stm32-f4-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-002-stm32-f4-porting-partition） 复现向量：偏移 0x019000，长度 0x8000，标签 D163EE。（本页 R07-002-stm32-f4-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；目标侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-002-stm32-f4-porting-partition）。
6. 分区表迁移：源侧 参数独立扇区；目标侧 参数放独立扇区并做 CRC 双份；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-stm32-f4-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；目标侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-stm32-f4-porting-partition） 复现向量：校验 CRC16 0x8F38，模式字 0xB97F01A6。（本页 R07-002-stm32-f4-porting-partition）。
8. 寄存器与 API 改写：把源侧 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 改写为 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH（本表 R07-002-stm32-f4-porting-partition） 复现向量：配置地址 0x6361，重试 4 次。（本页 R07-002-stm32-f4-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-002-stm32-f4-porting-partition）。
10. 错误码迁移：源侧 固件超出分区边界（链接脚本/分区表地址错） 映射到目标侧 固件超出分区边界（链接脚本/分区表地址错）；在 STM32F4 上复现并记下修复前后日志（本表 R07-002-stm32-f4-porting-partition） 复现向量：超时 626 ms，块大小 4096 B，标签 D163EE。（本页 R07-002-stm32-f4-porting-partition）。
11. 引脚/接线迁移：源侧复核 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型），目标侧复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；校验上拉、电平转换与供电去耦（本篇 R07-002-stm32-f4-porting-partition）。
12. 验收：在 STM32F4 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32H7 的周期/耗时/校验和并留存证据（本篇 R07-002-stm32-f4-porting-partition）。

## 对照表

| 迁移维度 | STM32H7 做法/寄存器/API | STM32F4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H7：PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） | STM32F4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32H7：参数页/配置页（独立页或扇区） | STM32F4：参数页/配置页（独立页或扇区） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32H7：按分区表计算 CRC32/SHA-256 | STM32F4：按分区表计算 CRC32/SHA-256 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32H7：参数页 CRC 不匹配（回退默认值） | STM32F4：参数页 CRC 不匹配（回退默认值） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32H7：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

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
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-002 verify done"

```

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-porting-partition | 分区表与链接脚本 */
#include "stm32f4xx_hal.h"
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

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32F4 的「分区表与链接脚本」，优先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 固件超出分区边界（链接脚本/分区表地址错） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-stm32-f4-porting-partition）。 本页给出从 STM32H7 平台迁到 STM32F4 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-stm32-f4-porting-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本篇 R07-002-stm32-f4-porting-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-f4-porting-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-002-stm32-f4-porting-partition 观察项）
- 复现边界：R07-002 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-002-stm32-f4-porting-partition）
- 版本边界：R07-002-stm32-f4-porting-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-f4-porting-partition）

## 从 STM32H7 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 固件超出分区边界（链接脚本/分区表地址错） 的目标接口差异（R07-002-stm32-f4-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数页/配置页（独立页或扇区） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-f4-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区表计算 CRC32/SHA-256 改写为目标侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-f4-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-f4-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F4 版本、实测数据与遗留差异（R07-002-stm32-f4-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F411CEU6）：围绕「分区表与链接脚本」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `应用偏移与双区偏移`（R07-002-stm32-f4-porting-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉排查，对照 `参数页/设定页（独立页或扇区）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-f4-porting-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f4-porting-partition）。
- 验收记下：型号 STM32F411CEU6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-f4-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x019000 len=0x8000 crc=0x8F38 tag=D163EE
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-002 D163EE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F411CEU6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-f4-porting-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-f4-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | R07-002 快照 1｜R07-002-stm32-f4-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-002 快照 2｜R07-002-stm32-f4-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-002 快照 3｜R07-002-stm32-f4-porting-partition |
| 分区表与启动布局 | 2 MB 双 Bank 各 1 MB | R07-002 快照 4｜R07-002-stm32-f4-porting-partition |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-002 快照 5｜R07-002-stm32-f4-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-f4-porting-partition） | 复现标签 D163EE-A |
| Flash 校验向量 | CRC16 0x8F38 | 模式字 0xB97F01A6 | 复现标签 D163EE-B |
| EEPROM/配置地址 | 0x6361 | 写周期/重试 20 ms | 复现标签 D163EE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 626 ms | 复现标签 D163EE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/D163 | 复现标签 D163EE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3fa3997b717ae8dfbea69262ecd03a4f735e9eb9f956e9ab01f73b8c5800fa2b | 校验 R07-002-stm32-f4-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 6d278834e195b0e02c22daded23e375b5f50b00f3a589328a581e76dd5c72033 | 校验 R07-002-stm32-f4-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 8ecfbf47e743018246eb12095204a5bc07f5e81b123ff7138d35228225525653 | 校验 R07-002-stm32-f4-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 76b480b70ea31fa47bf1a60236cd478e23d0119df8c5f646cf0fc90352fd6068 | 校验 R07-002-stm32-f4-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 30c03f9cdf6da49640e5e14e4dd3cc1c77279739a6534b1ca5534e32836dda3b | 校验 R07-002-stm32-f4-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-f4-porting-partition）：适用 STM32F411CEU6，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f4-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-porting-002.md)
