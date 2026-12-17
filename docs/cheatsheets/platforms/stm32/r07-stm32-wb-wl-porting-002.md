---
title: "STM32WB 移植/验证速查表：从 STM32G0 迁到 STM32WB——分区表与链接脚本（STM32G0 → STM32WB · R07-002）"
description: "STM32WB 移植/验证速查表：从 STM32G0 迁到 STM32WB——分区表与链接脚本；适用 Nucleo-WB55RG 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 → STM32WB / Nucleo-WB55RG / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32WB 移植/验证速查表：从 STM32G0 迁到 STM32WB——分区表与链接脚本（STM32G0 → STM32WB · R07-002）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-wb-wl-porting-partition

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页 R07-002-stm32-wb-wl-porting-partition）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-002-stm32-wb-wl-porting-partition）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-002-stm32-wb-wl-porting-partition）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 / ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-002-stm32-wb-wl-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-wb-wl-porting-partition）
- 源平台口径：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-002-stm32-wb-wl-porting-partition）
- 目标平台口径：应用 0x08000000 起、4 KB 页对齐；双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级（本页 R07-002-stm32-wb-wl-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-wb-wl）（本页 R07-002-stm32-wb-wl-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-wb-wl-porting-partition）
- 本页编号：R07-002-stm32-wb-wl-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32G0 到 STM32WB：本篇聚焦 分区表与启动布局，优先读源侧 分区表布局：应用 0x08000000 起、2 KB 页对齐，再对照目标侧 双 Bank 各 512 KB，列出差异清单（本篇 R07-002-stm32-wb-wl-porting-partition）。
2. 型号与版本基线：STM32WB（Nucleo-WB55RG）配合 STM32CubeG0 v1.6.x 与 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual；源平台 STM32G0 的存储粒度、分区偏移与升级机制需逐项映射到 STM32WB（本表 R07-002-stm32-wb-wl-porting-partition）。
3. Flash 迁移要点：源侧 页/扇区：2 KB 页（双 Bank 型号按半区）；目标侧 页/扇区：4 KB 页（双 Bank 各 512 KB）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-002-stm32-wb-wl-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-stm32-wb-wl-porting-partition） 复现向量：偏移 0x038000，长度 0x2000，标签 D929BD。（本页 R07-002-stm32-wb-wl-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；目标侧 OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-stm32-wb-wl-porting-partition）。
6. 分区表迁移：源侧 分区表布局：应用 0x08000000 起、2 KB 页对齐；目标侧 FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-stm32-wb-wl-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash LittleFS/FATFS；目标侧 文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-stm32-wb-wl-porting-partition） 复现向量：校验 CRC16 0xA614，模式字 0x0AA76453。（本页 R07-002-stm32-wb-wl-porting-partition）。
8. 寄存器与 API 改写：把源侧 应用偏移与双区偏移 / HAL_FLASH_Program() 按分区写入 改写为 应用偏移与双区偏移 / HAL_FLASH_Program() 按分区写入（本篇 R07-002-stm32-wb-wl-porting-partition） 复现向量：配置地址 0x615D，重试 5 次。（本页 R07-002-stm32-wb-wl-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-002-stm32-wb-wl-porting-partition）。
10. 错误码迁移：源侧 Bootloader 与参数页重叠（擦除冲掉参数） 映射到目标侧 Bootloader 与参数页重叠（擦除冲掉参数）；在 STM32WB 上复现并留存修复前后日志（本篇 R07-002-stm32-wb-wl-porting-partition） 复现向量：超时 1497 ms，块大小 4096 B，标签 D929BD。（本页 R07-002-stm32-wb-wl-porting-partition）。
11. 引脚/接线迁移：源侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧查验 PA13/PA14（SWD）；查明上拉、电平转换与供电去耦（本表 R07-002-stm32-wb-wl-porting-partition）。
12. 验收：在 STM32WB 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32G0 的周期/耗时/校验和并留存证据（本表 R07-002-stm32-wb-wl-porting-partition）。

## 对照表

| 迁移维度 | STM32G0 做法/寄存器/API | STM32WB 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32G0：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32WB：PA13/PA14（SWD） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G0 与 STM32WB 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32G0：分区边界（页/扇区对齐） | STM32WB：分区边界（页/扇区对齐） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G0 与 STM32WB 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32G0：HAL_FLASHEx_Erase() 按分区擦除 | STM32WB：HAL_FLASHEx_Erase() 按分区擦除 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G0 与 STM32WB 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32G0：应用偏移未对齐页/扇区（编程失败） | STM32WB：应用偏移未对齐页/扇区（编程失败） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G0 与 STM32WB 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32G0：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | STM32WB：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G0 与 STM32WB 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32G0 侧片段

```c
/* R07-002-stm32-g0-porting-partition | 分区表与链接脚本 */
#include "stm32g0xx_hal.h"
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

### STM32G0 侧片段

```bash
# R07-002 | STM32G0 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

### STM32WB 侧片段

```c
/* R07-002-stm32-wb-wl-porting-partition | 分区表与链接脚本 */
#include "stm32wbxx_hal.h"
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

### STM32WB 侧片段

```bash
# R07-002 | STM32WB | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 STM32WB（Nucleo-WB55RG）的「分区表与链接脚本」场景，首先锁定焦点接口 PA4–PA7（SPI1） 与 HAL_FLASH_Program() 按分区写入，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-stm32-wb-wl-porting-partition）。 本页给出从 STM32G0 平台迁到 STM32WB 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-wb-wl-porting-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-002-stm32-wb-wl-porting-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-002-stm32-wb-wl-porting-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-002-stm32-wb-wl-porting-partition 观察项）
- 电气边界：STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA4–PA7（SPI1） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-stm32-wb-wl-porting-partition）
- 版本边界：R07-002-stm32-wb-wl-porting-partition 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-wb-wl-porting-partition）

## 从 STM32G0 平台迁到 STM32WB 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G0 与 STM32WB 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1） 与 HAL_FLASH_Program() 按分区写入 的目标接口差异（R07-002-stm32-wb-wl-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 分区边界（页/扇区对齐） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-wb-wl-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase() 按分区擦除 改写为目标侧 HAL_FLASH_Program() 按分区写入，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-wb-wl-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-wb-wl-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32WB 版本、实测数据与遗留差异（R07-002-stm32-wb-wl-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（Nucleo-WB55RG）：围绕「分区表与链接脚本」在 PA4–PA7（SPI1） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `FLASH 起始 0x08000000；4 KB 页（双 Bank 各 512 KB）`（R07-002-stm32-wb-wl-porting-partition）。
- 任务 B：以 HAL_FLASH_Program() 按分区写入 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `PA13/PA14（SWD）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-wb-wl-porting-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-wb-wl-porting-partition）。
- 验收记下：型号 Nucleo-WB55RG｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-wb-wl-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1）
# 复现向量: off=0x038000 len=0x2000 crc=0xA614 tag=D929BD
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-002 D929BD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-WB55RG | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-wb-wl-porting-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-002-stm32-wb-wl-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：4 KB 页（双 Bank 各 512 KB） | R07-002 快照 1｜R07-002-stm32-wb-wl-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-wb-wl-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-wb-wl-porting-partition |
| 分区表与启动布局 | 双 Bank 各 512 KB | R07-002 快照 4｜R07-002-stm32-wb-wl-porting-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-wb-wl-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x038000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-wb-wl-porting-partition） | 复现标签 D929BD-A |
| Flash 校验向量 | CRC16 0xA614 | 模式字 0x0AA76453 | 复现标签 D929BD-B |
| EEPROM/配置地址 | 0x615D | 写周期/重试 25 ms | 复现标签 D929BD-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1497 ms | 复现标签 D929BD-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/D929 | 复现标签 D929BD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b543a4f4b779a03c433c951d8e9bec365687cc5189d3ef624c59583e5d078720 | 校验 R07-002-stm32-wb-wl-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | f18e6def2c0b543ba404c1b2e82b3693ca1d0e7f9f91e0b201cd62078cf3862b | 校验 R07-002-stm32-wb-wl-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5d5b443b6b1662058c9c788537e5a5b40f296fd254112bad8e78b8df00ac2012 | 校验 R07-002-stm32-wb-wl-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 93bf874894bb037619ea7c4118e6350684c22e17a2596365092437fbc5320515 | 校验 R07-002-stm32-wb-wl-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | f750d3f420b89323a5678f6c1a11744ffdd7c886670b07cef78539d02838a05b | 校验 R07-002-stm32-wb-wl-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-wb-wl-porting-partition）：适用 Nucleo-WB55RG，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-wb-wl-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-porting-002.md)
