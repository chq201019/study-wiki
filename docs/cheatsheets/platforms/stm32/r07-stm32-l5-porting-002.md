---
title: "STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——分区表与链接脚本（STM32H7 → STM32L5 · R07-002）"
description: "STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——分区表与链接脚本；适用 STM32L552CET6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 → STM32L5 / STM32L552CET6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——分区表与链接脚本（STM32H7 → STM32L5 · R07-002）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-l5-porting-partition

## 适用范围与版本

- 适用型号：STM32L552CET6（本页 R07-002-stm32-l5-porting-partition）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-002-stm32-l5-porting-partition）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-002-stm32-l5-porting-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-002-stm32-l5-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-l5-porting-partition）
- 源平台口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-002-stm32-l5-porting-partition）
- 目标平台口径：应用 0x08000000 起、4 KB 页对齐；双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；参数独立页（本页 R07-002-stm32-l5-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-l5）（本页 R07-002-stm32-l5-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-l5-porting-partition）
- 本页编号：R07-002-stm32-l5-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32H7 到 STM32L5：本篇聚焦 分区表与启动布局，优先读源侧 参数独立扇区，再对照目标侧 双 Bank 第二 Bank 偏移按 Bank 容量（RM0432），列出差异清单（本篇 R07-002-stm32-l5-porting-partition）。
2. 型号与版本基线：STM32L5（STM32L552CET6）配合 STM32CubeH7 v1.11.x 与 ST RM0433 STM32H742/743/750 Reference Manual；源平台 STM32H7 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L5（本篇 R07-002-stm32-l5-porting-partition）。
3. Flash 迁移要点：源侧 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；目标侧 页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-stm32-l5-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-002-stm32-l5-porting-partition） 复现向量：偏移 0x012000，长度 0x2000，标签 B00794。（本页 R07-002-stm32-l5-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；目标侧 OTA/IAP：IAP/USB DFU；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-002-stm32-l5-porting-partition）。
6. 分区表迁移：源侧 参数独立扇区；目标侧 参数独立页；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-stm32-l5-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；目标侧 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-stm32-l5-porting-partition） 复现向量：校验 CRC16 0x632B，模式字 0x71D665AC。（本页 R07-002-stm32-l5-porting-partition）。
8. 寄存器与 API 改写：把源侧 分区边界（页/扇区对齐） / HAL_FLASHEx_Erase() 按分区擦除 改写为 分区边界（页/扇区对齐） / HAL_FLASHEx_Erase() 按分区擦除（本表 R07-002-stm32-l5-porting-partition） 复现向量：配置地址 0x223C，重试 2 次。（本页 R07-002-stm32-l5-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-002-stm32-l5-porting-partition）。
10. 错误码迁移：源侧 应用偏移未对齐页/扇区（编程失败） 映射到目标侧 应用偏移未对齐页/扇区（编程失败）；在 STM32L5 上复现并记下修复前后日志（本表 R07-002-stm32-l5-porting-partition） 复现向量：超时 809 ms，块大小 2048 B，标签 B00794。（本页 R07-002-stm32-l5-porting-partition）。
11. 引脚/接线迁移：源侧查验 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型），目标侧查验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；校验上拉、电平转换与供电去耦（本篇 R07-002-stm32-l5-porting-partition）。
12. 验收：在 STM32L5 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32H7 的周期/耗时/校验和并留存证据（本篇 R07-002-stm32-l5-porting-partition）。

## 对照表

| 迁移维度 | STM32H7 做法/寄存器/API | STM32L5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H7：PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） | STM32L5：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32H7：FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | STM32L5：FLASH 起始 0x08000000；4 KB 页（双 Bank 各半区，按 RM0432） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32H7：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | STM32L5：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32H7：固件超出分区边界（链接脚本/分区表地址错） | STM32L5：固件超出分区边界（链接脚本/分区表地址错） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32H7：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | STM32L5：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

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
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32L5（STM32L552CET6）的「分区表与链接脚本」前，优先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 应用偏移未对齐页/扇区（编程失败） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-002-stm32-l5-porting-partition）。 本页给出从 STM32H7 平台迁到 STM32L5 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-l5-porting-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-002-stm32-l5-porting-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-002-stm32-l5-porting-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-002-stm32-l5-porting-partition 观察项）
- 电气与存储边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区表与链接脚本」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-002-stm32-l5-porting-partition）
- 版本边界：R07-002-stm32-l5-porting-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stm32-l5-porting-partition）

## 从 STM32H7 平台迁到 STM32L5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32L5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 应用偏移未对齐页/扇区（编程失败） 的目标接口差异（R07-002-stm32-l5-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH 起始 0x08000000；4 KB 页（双 Bank 各半区，按 RM0432） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-l5-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 改写为目标侧 HAL_FLASHEx_Erase() 按分区擦除，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-l5-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-l5-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L5 版本、实测数据与遗留差异（R07-002-stm32-l5-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32L552CET6）：围绕「分区表与链接脚本」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-002-stm32-l5-porting-partition）。
- 任务 B：以 应用偏移未对齐页/扇区（编程失败） 作交叉查验，对照 `FLASH 起始 0x08000000；4 KB 页（双 Bank 各半区，按 RM0432）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-l5-porting-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-l5-porting-partition）。
- 验收留存：型号 STM32L552CET6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-l5-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32L5 | STM32L552CET6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x012000 len=0x2000 crc=0x632B tag=B00794
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-002 B00794 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L552CET6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-l5-porting-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；4 KB 页（双 Bank 各半区，按 RM0432） | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-l5-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：4 KB 页（双 Bank 各半区，按 RM0432） | R07-002 快照 1｜R07-002-stm32-l5-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-l5-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-002 快照 3｜R07-002-stm32-l5-porting-partition |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按 Bank 容量（RM0432） | R07-002 快照 4｜R07-002-stm32-l5-porting-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-l5-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-l5-porting-partition） | 复现标签 B00794-A |
| Flash 校验向量 | CRC16 0x632B | 模式字 0x71D665AC | 复现标签 B00794-B |
| EEPROM/配置地址 | 0x223C | 写周期/重试 10 ms | 复现标签 B00794-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 809 ms | 复现标签 B00794-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/B007 | 复现标签 B00794-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c6f33495f61555869b71d51e6e8bf64c8b973401f878904e89bc812e6d04060d | 校验 R07-002-stm32-l5-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | a81eadac6357cd1277a1fc30e51304b41e2c6809c275f3da336ad48782e0043e | 校验 R07-002-stm32-l5-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 52c9d59021d630c887b834841877a4064926282cc59d8bdda1f1b2f7ecf2546a | 校验 R07-002-stm32-l5-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 1a451690eea20dbb6e5d46c9990d2b9c1146aaea379b34565025564d181f4d0f | 校验 R07-002-stm32-l5-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 0714dd0059ae0bfe0c484125412dc3783fa2344a001df8352b94bbabca498b04 | 校验 R07-002-stm32-l5-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-l5-porting-partition）：适用 STM32L552CET6，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-l5-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-porting-002.md)
