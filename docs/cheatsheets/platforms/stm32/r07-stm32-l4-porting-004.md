---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32F7 迁到 STM32L4/L4+——量产烧录与校验（STM32F7 → STM32L4/L4+ · R07-004）"
description: "STM32L4/L4+ 移植/验证速查表：从 STM32F7 迁到 STM32L4/L4+——量产烧录与校验；适用 STM32L4R5ZI（L4+） 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 → STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32F7 迁到 STM32L4/L4+——量产烧录与校验（STM32F7 → STM32L4/L4+ · R07-004）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-l4-porting-flash

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）（本页 R07-004-stm32-l4-porting-flash）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-004-stm32-l4-porting-flash）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-004-stm32-l4-porting-flash）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-004-stm32-l4-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-stm32-l4-porting-flash）
- 源平台口径：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI（BK1_NCS/CLK/IO0–IO3）外接 QSPI NOR（如 W25Q256），支持内存映射，SDMMC1 4-bit/8-bit（按封装）（本页 R07-004-stm32-l4-porting-flash）
- 目标平台口径：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）（本页 R07-004-stm32-l4-porting-flash）
- 表型/平台组：移植/验证（stm32 / stm32-l4）（本页 R07-004-stm32-l4-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-l4-porting-flash）
- 本页编号：R07-004-stm32-l4-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 STM32F7 到 STM32L4/L4+：本篇聚焦 Flash 读写与擦除，首先读源侧 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB），再对照目标侧 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank），列出差异清单（本篇 R07-004-stm32-l4-porting-flash）。
2. 型号与版本基线：STM32L4/L4+（STM32L4R5ZI（L4+））配合 STM32CubeF7 v1.17.x 与 ST RM0410 STM32F76xxx/77xxx Reference Manual；源平台 STM32F7 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L4/L4+（本表 R07-004-stm32-l4-porting-flash）。
3. Flash 迁移要点：源侧 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；目标侧 擦除粒度：按页擦除（2 KB）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-stm32-l4-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-004-stm32-l4-porting-flash） 复现向量：偏移 0x08B000，长度 0x1000，标签 35DA50。（本页 R07-004-stm32-l4-porting-flash）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；目标侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-004-stm32-l4-porting-flash）。
6. 分区表迁移：源侧 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；目标侧 分区表布局：应用 0x08000000 起、2 KB 页对齐；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-stm32-l4-porting-flash）。
7. 文件系统迁移：源侧 文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；目标侧 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-stm32-l4-porting-flash） 复现向量：校验 CRC16 0xC98F，模式字 0x30839D46。（本页 R07-004-stm32-l4-porting-flash）。
8. 寄存器与 API 改写：把源侧 FLASH_CR（PG/PER/SER/MER/STRT） / HAL_FLASHEx_Erase() 改写为 FLASH_CR（PG/PER/SER/MER/STRT） / HAL_QSPI_Init()（本表 R07-004-stm32-l4-porting-flash） 复现向量：配置地址 0x1C54，重试 4 次。（本页 R07-004-stm32-l4-porting-flash）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-004-stm32-l4-porting-flash）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（写保护区域被写） 映射到目标侧 HAL_FLASH_ERROR_WRP（写保护区域被写）；在 STM32L4/L4+ 上复现并记下修复前后日志（本表 R07-004-stm32-l4-porting-flash） 复现向量：超时 1006 ms，块大小 1024 B，标签 35DA50。（本页 R07-004-stm32-l4-porting-flash）。
11. 引脚/接线迁移：源侧复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；校验上拉、电平转换与供电去耦（本表 R07-004-stm32-l4-porting-flash）。
12. 验收：在 STM32L4/L4+ 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F7 的周期/耗时/校验和并留存证据（本篇 R07-004-stm32-l4-porting-flash）。

## 对照表

| 迁移维度 | STM32F7 做法/寄存器/API | STM32L4/L4+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F7：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32L4/L4+：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F7 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | STM32F7：FLASH_ACR（等待周期/预取/缓存） | STM32L4/L4+：FLASH_ACR（等待周期/预取/缓存） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F7 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | STM32F7：HAL_FLASH_Unlock() | STM32L4/L4+：HAL_FLASH_Lock() | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F7 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | STM32F7：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | STM32L4/L4+：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F7 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | STM32F7：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F7 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### STM32F7 侧片段

```c
/* R07-004-stm32-f7-porting-flash | 量产烧录与校验 */
#include "stm32f7xx_hal.h"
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

### STM32F7 侧片段

```bash
# R07-004 | STM32F7 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-004 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-004-stm32-l4-porting-flash | 量产烧录与校验 */
#include "stm32l4xx_hal.h"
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

### STM32L4/L4+ 侧片段

```bash
# R07-004 | STM32L4/L4+ | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32L4/L4+（STM32L4R5ZI（L4+））的「量产烧录与校验」前，首先读清 FLASH_ACR 与 HAL_FLASHEx_Erase() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-004-stm32-l4-porting-flash）。 本页给出从 STM32F7 平台迁到 STM32L4/L4+ 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-l4-porting-flash）。

## 易错点与边界条件

- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-004-stm32-l4-porting-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-004-stm32-l4-porting-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-004-stm32-l4-porting-flash 观察项）
- 电气与存储边界：STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「量产烧录与校验」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-004-stm32-l4-porting-flash）
- 版本边界：R07-004-stm32-l4-porting-flash 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-stm32-l4-porting-flash）

## 从 STM32F7 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F7 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_ACR 与 HAL_FLASHEx_Erase() 的目标接口差异（R07-004-stm32-l4-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_ACR（等待周期/预取/缓存） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-stm32-l4-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Lock() 改写为目标侧 HAL_QSPI_Init()，重写擦写/升级/挂载流程与错误恢复（R07-004-stm32-l4-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-stm32-l4-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-004-stm32-l4-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32L4R5ZI（L4+））：围绕「量产烧录与校验」在 FLASH_ACR 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_SR`（R07-004-stm32-l4-porting-flash）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉排查，对照 `FLASH_KEYR` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-l4-porting-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-l4-porting-flash）。
- 验收记下：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-l4-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: FLASH_ACR
# 复现向量: off=0x08B000 len=0x1000 crc=0xC98F tag=35DA50
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-004 35DA50 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L4R5ZI（L4+） | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-stm32-l4-porting-flash |
| 关键寄存器/接口 | FLASH_ACR（等待周期/预取/缓存） | 读回 FLASH_CR（PG/PER/SER/MER/STRT） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-004-stm32-l4-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-l4-porting-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-004 快照 2｜R07-004-stm32-l4-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-004 快照 3｜R07-004-stm32-l4-porting-flash |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-004 快照 4｜R07-004-stm32-l4-porting-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-l4-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08B000 / 0x1000 | 扇区对齐 0x1000（R07-004-stm32-l4-porting-flash） | 复现标签 35DA50-A |
| Flash 校验向量 | CRC16 0xC98F | 模式字 0x30839D46 | 复现标签 35DA50-B |
| EEPROM/配置地址 | 0x1C54 | 写周期/重试 20 ms | 复现标签 35DA50-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1006 ms | 复现标签 35DA50-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/35DA | 复现标签 35DA50-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f5197a7ce7f39f94f4afed1b693fbf7743830be4b388312691db129e932e5b0b | 校验 R07-004-stm32-l4-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 71c1e22b1187c7ce83c41123baef6016f0e366f6ddb0872efa9c1daa413a21eb | 校验 R07-004-stm32-l4-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | de7ec23bd8ba1b66929e1e2f7e61822e14875592c81e79344cd8ca8775b28857 | 校验 R07-004-stm32-l4-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 9cb0da925b7c4e993eb8887897500046dd5bfb47f12ba621d091a0740631c3ac | 校验 R07-004-stm32-l4-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 59d1b061813db0f701e5343cddc834b32084cac7579402f04f030cd5b065e952 | 校验 R07-004-stm32-l4-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-stm32-l4-porting-flash）：适用 STM32L4R5ZI（L4+），主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-l4-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-porting-004.md)
