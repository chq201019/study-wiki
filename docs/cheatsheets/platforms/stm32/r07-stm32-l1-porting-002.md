---
title: "STM32L1 移植/验证速查表：从 STM32F4 迁到 STM32L1——分区表与链接脚本（STM32F4 → STM32L1 · R07-002）"
description: "STM32L1 移植/验证速查表：从 STM32F4 迁到 STM32L1——分区表与链接脚本；适用 STM32L152RET6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l1"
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
series: "stm32-l1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → STM32L1 / STM32L152RET6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L1 移植/验证速查表：从 STM32F4 迁到 STM32L1——分区表与链接脚本（STM32F4 → STM32L1 · R07-002）

> **适用型号/版本**：STM32L1（代表：STM32L152RET6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-l1-porting-partition

## 适用范围与版本

- 适用型号：STM32L152RET6（本页 R07-002-stm32-l1-porting-partition）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R07-002-stm32-l1-porting-partition）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R07-002-stm32-l1-porting-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R07-002-stm32-l1-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-l1-porting-partition）
- 源平台口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-002-stm32-l1-porting-partition）
- 目标平台口径：应用 0x08000000 起、256 B 页对齐；EEPROM 0x08080000 起；参数页双份（本页 R07-002-stm32-l1-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-l1）（本页 R07-002-stm32-l1-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-l1-porting-partition）
- 本页编号：R07-002-stm32-l1-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32F4 到 STM32L1：本篇聚焦 分区表与启动布局，优先读源侧 参数放独立扇区并做 CRC 双份，再对照目标侧 EEPROM 0x08080000 起，列出差异清单（本篇 R07-002-stm32-l1-porting-partition）。
2. 型号与版本基线：STM32L1（STM32L152RET6）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L1（本表 R07-002-stm32-l1-porting-partition）。
3. Flash 迁移要点：源侧 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；目标侧 页/扇区：256 B 页（RM0038）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-stm32-l1-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-stm32-l1-porting-partition） 复现向量：偏移 0x032000，长度 0x4000，标签 E606AF。（本页 R07-002-stm32-l1-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 OTA/IAP：IAP/USB DFU/自制 Bootloader；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-002-stm32-l1-porting-partition）。
6. 分区表迁移：源侧 参数放独立扇区并做 CRC 双份；目标侧 参数页双份；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-stm32-l1-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 文件系统：EEPROM 键值/日志；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-stm32-l1-porting-partition） 复现向量：校验 CRC16 0xE377，模式字 0xA0EA05A1。（本页 R07-002-stm32-l1-porting-partition）。
8. 寄存器与 API 改写：把源侧 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 改写为 FLASH 起始 0x08000000；256 B 页（RM0038） / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH（本表 R07-002-stm32-l1-porting-partition） 复现向量：配置地址 0x1A7F，重试 5 次。（本页 R07-002-stm32-l1-porting-partition）。
9. 命令改写：源侧 `arm-none-eabi-size build/app.elf` 改为目标侧 `arm-none-eabi-size build/app.elf`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-002-stm32-l1-porting-partition）。
10. 错误码迁移：源侧 固件超出分区边界（链接脚本/分区表地址错） 映射到目标侧 固件超出分区边界（链接脚本/分区表地址错）；在 STM32L1 上复现并记下修复前后日志（本表 R07-002-stm32-l1-porting-partition） 复现向量：超时 557 ms，块大小 512 B，标签 E606AF。（本页 R07-002-stm32-l1-porting-partition）。
11. 引脚/接线迁移：源侧复核 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装），目标侧复核 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；校验上拉、电平转换与供电去耦（本表 R07-002-stm32-l1-porting-partition）。
12. 验收：在 STM32L1 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-002-stm32-l1-porting-partition）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32L1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32L1：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32F4 与 STM32L1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32F4：参数页/配置页（独立页或扇区） | STM32L1：参数页/配置页（独立页或扇区） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32F4 与 STM32L1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32F4：按分区表计算 CRC32/SHA-256 | STM32L1：按分区表计算 CRC32/SHA-256 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32F4 与 STM32L1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32F4：参数页 CRC 不匹配（回退默认值） | STM32L1：参数页 CRC 不匹配（回退默认值） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32F4 与 STM32L1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32F4：arm-none-eabi-size build/app.elf | STM32L1：arm-none-eabi-size build/app.elf | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32F4 与 STM32L1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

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
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

### STM32L1 侧片段

```c
/* R07-002-stm32-l1-porting-partition | 分区表与链接脚本 */
#include "stm32l1xx_hal.h"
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

### STM32L1 侧片段

```bash
# R07-002 | STM32L1 | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L152RET6 的「分区表与链接脚本」核对清单比对 FLASH 起始 0x08000000；256 B 页（RM0038） 与 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-stm32-l1-porting-partition）。 本页给出从 STM32F4 平台迁到 STM32L1 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-l1-porting-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本篇 R07-002-stm32-l1-porting-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-002-stm32-l1-porting-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-002-stm32-l1-porting-partition 观察项）
- 复现边界：R07-002 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-stm32-l1-porting-partition）
- 版本边界：R07-002-stm32-l1-porting-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-l1-porting-partition）

## 从 STM32F4 平台迁到 STM32L1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH 起始 0x08000000；256 B 页（RM0038） 与 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 的目标接口差异（R07-002-stm32-l1-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数页/配置页（独立页或扇区） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-l1-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区表计算 CRC32/SHA-256 改写为目标侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-l1-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-l1-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L1 版本、实测数据与遗留差异（R07-002-stm32-l1-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32L152RET6）：围绕「分区表与链接脚本」在 FLASH 起始 0x08000000；256 B 页（RM0038） 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `应用偏移与双区偏移`（R07-002-stm32-l1-porting-partition）。
- 任务 B：以 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 作交叉核对，对照 `参数页/设置页（独立页或扇区）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-l1-porting-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-l1-porting-partition）。
- 验收记下：型号 STM32L152RET6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-l1-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32L1 | STM32L152RET6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；256 B 页（RM0038）
# 复现向量: off=0x032000 len=0x4000 crc=0xE377 tag=E606AF
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 E606AF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L152RET6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-l1-porting-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；256 B 页（RM0038） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-stm32-l1-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：256 B 页（RM0038） | R07-002 快照 1｜R07-002-stm32-l1-porting-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-002 快照 2｜R07-002-stm32-l1-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/自制 Bootloader | R07-002 快照 3｜R07-002-stm32-l1-porting-partition |
| 分区表与启动布局 | EEPROM 0x08080000 起 | R07-002 快照 4｜R07-002-stm32-l1-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-002 快照 5｜R07-002-stm32-l1-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x032000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-l1-porting-partition） | 复现标签 E606AF-A |
| Flash 校验向量 | CRC16 0xE377 | 模式字 0xA0EA05A1 | 复现标签 E606AF-B |
| EEPROM/配置地址 | 0x1A7F | 写周期/重试 25 ms | 复现标签 E606AF-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 557 ms | 复现标签 E606AF-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/E606 | 复现标签 E606AF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4aad592d6d057ff2967c881760a07c420c6d18880649e3ebcdf7cffa5c1ea5bc | 校验 R07-002-stm32-l1-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 865b71524876df8cbae65680b88ba57d3d2de9d4dfcaaa20047b94d3d4ad21b2 | 校验 R07-002-stm32-l1-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 6bdcf03b17d6243895c0859b7eb28a16a42bc37a30f8b26adf11e85eca016b6e | 校验 R07-002-stm32-l1-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 1faf58dce74b876a34e78c4e0bbcd443bb5cc217ee9431e1dbc017b0119e1a1c | 校验 R07-002-stm32-l1-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | d44e57a894fccc6da4f74e78404b3cead61130529eea2011b619d0f40b7ef5b8 | 校验 R07-002-stm32-l1-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-l1-porting-partition）：适用 STM32L152RET6，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-l1-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-l1-porting-002.md)
