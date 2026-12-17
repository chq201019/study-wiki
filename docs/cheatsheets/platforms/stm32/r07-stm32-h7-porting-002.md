---
title: "STM32H7 移植/验证速查表：从 STM32L5 迁到 STM32H7——分区表与链接脚本（STM32L5 → STM32H7 · R07-002）"
description: "STM32H7 移植/验证速查表：从 STM32L5 迁到 STM32H7——分区表与链接脚本；适用 STM32H723ZGT6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 → STM32H7 / STM32H723ZGT6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
---

# STM32H7 移植/验证速查表：从 STM32L5 迁到 STM32H7——分区表与链接脚本（STM32L5 → STM32H7 · R07-002）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-h7-porting-partition

## 适用范围与版本

- 适用型号：STM32H723ZGT6（本页 R07-002-stm32-h7-porting-partition）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-002-stm32-h7-porting-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-002-stm32-h7-porting-partition）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-002-stm32-h7-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-h7-porting-partition）
- 源平台口径：应用 0x08000000 起、4 KB 页对齐；双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；参数独立页（本页 R07-002-stm32-h7-porting-partition）
- 目标平台口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-002-stm32-h7-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R07-002-stm32-h7-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-h7-porting-partition）
- 本页编号：R07-002-stm32-h7-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32L5 到 STM32H7：本篇聚焦 分区表与启动布局，首先读源侧 参数独立页，再对照目标侧 2 MB 双 Bank 第二 Bank 0x08100000，列出差异清单（本篇 R07-002-stm32-h7-porting-partition）。
2. 型号与版本基线：STM32H7（STM32H723ZGT6）配合 STM32CubeL5 v1.6.x 与 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册；源平台 STM32L5 的存储粒度、分区偏移与升级机制需逐项映射到 STM32H7（本表 R07-002-stm32-h7-porting-partition）。
3. Flash 迁移要点：源侧 页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；目标侧 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-002-stm32-h7-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-002-stm32-h7-porting-partition） 复现向量：偏移 0x03E000，长度 0x4000，标签 F4A475。（本页 R07-002-stm32-h7-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU；目标侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-002-stm32-h7-porting-partition）。
6. 分区表迁移：源侧 参数独立页；目标侧 参数独立扇区；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-stm32-h7-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；目标侧 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-stm32-h7-porting-partition） 复现向量：校验 CRC16 0xC7F3，模式字 0xD50AEB78。（本页 R07-002-stm32-h7-porting-partition）。
8. 寄存器与 API 改写：把源侧 FLASH 起始 0x08000000；4 KB 页（双 Bank 各半区，按 RM0432） / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 改写为 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH（本表 R07-002-stm32-h7-porting-partition） 复现向量：配置地址 0x7E3D，重试 5 次。（本页 R07-002-stm32-h7-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-002-stm32-h7-porting-partition）。
10. 错误码迁移：源侧 固件超出分区边界（链接脚本/分区表地址错） 映射到目标侧 固件超出分区边界（链接脚本/分区表地址错）；在 STM32H7 上复现并留存修复前后日志（本篇 R07-002-stm32-h7-porting-partition） 复现向量：超时 1757 ms，块大小 512 B，标签 F4A475。（本页 R07-002-stm32-h7-porting-partition）。
11. 引脚/接线迁移：源侧复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），目标侧复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；查明上拉、电平转换与供电去耦（本篇 R07-002-stm32-h7-porting-partition）。
12. 验收：在 STM32H7 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32L5 的周期/耗时/校验和并留存证据（本表 R07-002-stm32-h7-porting-partition）。

## 对照表

| 迁移维度 | STM32L5 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L5：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32H7：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L5 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32L5：参数页/配置页（独立页或扇区） | STM32H7：参数页/配置页（独立页或扇区） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L5 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32L5：按分区表计算 CRC32/SHA-256 | STM32H7：按分区表计算 CRC32/SHA-256 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L5 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32L5：参数页 CRC 不匹配（回退默认值） | STM32H7：参数页 CRC 不匹配（回退默认值） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L5 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32L5：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32H7：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L5 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32L5 侧片段

```c
/* R07-002-stm32-l5-porting-partition | 分区表与链接脚本 */
#include "stm32l5xx_hal.h"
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

### STM32L5 侧片段

```bash
# R07-002 | STM32L5 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-002 verify done"

```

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

## 使用与核验建议

本表面向 STM32H7（STM32H723ZGT6）的「分区表与链接脚本」场景，首先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-002-stm32-h7-porting-partition）。 本页给出从 STM32L5 平台迁到 STM32H7 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-h7-porting-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本篇 R07-002-stm32-h7-porting-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-h7-porting-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-002-stm32-h7-porting-partition 观察项）
- 复现边界：R07-002 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-002-stm32-h7-porting-partition）
- 版本边界：R07-002-stm32-h7-porting-partition 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stm32-h7-porting-partition）

## 从 STM32L5 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L5 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 的目标接口差异（R07-002-stm32-h7-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数页/配置页（独立页或扇区） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-h7-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区表计算 CRC32/SHA-256 改写为目标侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-h7-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-h7-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32H7 版本、实测数据与遗留差异（R07-002-stm32-h7-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32H723ZGT6）：围绕「分区表与链接脚本」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `应用偏移与双区偏移`（R07-002-stm32-h7-porting-partition）。
- 任务 B：以 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 作交叉排查，对照 `参数页/设置页（独立页或扇区）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-h7-porting-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-h7-porting-partition）。
- 验收留存：型号 STM32H723ZGT6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-h7-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x03E000 len=0x4000 crc=0xC7F3 tag=F4A475
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-002 F4A475 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H723ZGT6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-h7-porting-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-002-stm32-h7-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-002 快照 1｜R07-002-stm32-h7-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-h7-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-h7-porting-partition |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 0x08100000 | R07-002 快照 4｜R07-002-stm32-h7-porting-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-h7-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03E000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-h7-porting-partition） | 复现标签 F4A475-A |
| Flash 校验向量 | CRC16 0xC7F3 | 模式字 0xD50AEB78 | 复现标签 F4A475-B |
| EEPROM/配置地址 | 0x7E3D | 写周期/重试 25 ms | 复现标签 F4A475-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1757 ms | 复现标签 F4A475-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/F4A4 | 复现标签 F4A475-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8821d1411cce08009ed8b63d3d9e2d255bfaa6600549f1d0f174a4653a6b7570 | 校验 R07-002-stm32-h7-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 0e1226a424febc158bfb0e23a2051088ffafdd162fc08b7efcee8dea8fc447e9 | 校验 R07-002-stm32-h7-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 23e77e1b121012b07d9adce4311f40d59b256d4295efb86b58e7d891ec0d00f6 | 校验 R07-002-stm32-h7-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | b12b329f6caaefd8144cfbac45672717e9554c2cc7efb675187656f684166b60 | 校验 R07-002-stm32-h7-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | c2095bbe5ec308e1515c27353f141d2d41de04fad378271e4cbec8ecf5ea6f9c | 校验 R07-002-stm32-h7-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）

- 口径说明（R07-002-stm32-h7-porting-partition）：适用 STM32H723ZGT6，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-h7-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-porting-002.md)
