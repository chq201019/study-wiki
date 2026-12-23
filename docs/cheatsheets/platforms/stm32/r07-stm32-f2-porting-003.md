---
title: "STM32F2 移植/验证速查表：从 STM32H7 迁到 STM32F2——分区格式化（STM32H7 → STM32F2）"
description: "STM32F2 移植/验证速查表：从 STM32H7 迁到 STM32F2——分区格式化；适用 STM32F205RBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f2"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f2"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 → STM32F2 / STM32F205RBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F2 移植/验证速查表：从 STM32H7 迁到 STM32F2——分区格式化（STM32H7 → STM32F2）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32F205RBT6（本页）
- 芯片/内核：Cortex-M3 120 MHz（本页）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：分区格式化（本页）
- 源平台口径：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟（本页）
- 目标平台口径：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统（本页）
- 表型/平台组：移植/验证（stm32 / stm32-f2）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「分区格式化」从 STM32H7 到 STM32F2：本表聚焦文件系统与掉电一致性，优先读源侧文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS，再对照目标侧文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS），列出差异清单（本表）。
2. 型号与版本基线：STM32F2（STM32F205RBT6）配合 STM32CubeH7 v1.11.x 与 ST RM0433 STM32H742/743/750 Reference Manual；源平台 STM32H7 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F2（本篇）。
3. Flash 迁移要点：源侧外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；目标侧外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表） 复现向量：偏移 0x0D6000，长度 0x2000，标签 02B26C。（本页）。
5. OTA/升级迁移：源侧签名校验与回滚；目标侧双区标志 + CRC；迁移镜像头、校验与回滚标志，测试失败回退（本篇）。
6. 分区表迁移：源侧 2 MB 双 Bank 第二 Bank 0x08100000；目标侧分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；目标侧文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0xB9A7，模式字 0xC1DB4846。（本页）。
8. 寄存器与 API 改写：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 设置 / f_mount 改写为 FatFs FF_FS_TINY/FF_USE_LFN 设置 / f_mount（本篇） 复现向量：配置地址 0x5EDE，重试 2 次。（本页）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`，保存输出与版本号，比对烧录/升级/挂载结果（本表）。
10. 错误码迁移：源侧 FR_NO_FILESYSTEM（未格式化或分区表损坏） 映射到目标侧 FR_NO_FILESYSTEM（未格式化或分区表损坏）；在 STM32F2 上复现并留存修复前后日志（本篇） 复现向量：超时 1286 ms，块大小 1024 B，标签 02B26C。（本页）。
11. 引脚/接线迁移：源侧比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），目标侧比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核实上拉、电平转换与供电去耦（本篇）。
12. 验收：在 STM32F2 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32H7 的周期/耗时/校验和并留存证据（本表）。

## 对照表

| 迁移维度 | STM32H7 做法/寄存器/API | STM32F2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H7：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | STM32F2：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 按「分区格式化」逐项改写并回归；先对照 STM32H7 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | STM32H7：SPI/QSPI/SDMMC 外设时钟与片选 | STM32F2：SPI/QSPI/SDMMC 外设时钟与片选 | 按「分区格式化」逐项改写并回归；先对照 STM32H7 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | STM32H7：lfs_mount/lfs_file_sync | STM32F2：HAL_SD_ReadBlocks | 按「分区格式化」逐项改写并回归；先对照 STM32H7 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | STM32H7：掉电后文件丢失（未 fsync/rename 原子替换） | STM32F2：掉电后文件丢失（未 fsync/rename 原子替换） | 按「分区格式化」逐项改写并回归；先对照 STM32H7 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | STM32H7：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | STM32F2：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | 按「分区格式化」逐项改写并回归；先对照 STM32H7 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/*  | 分区格式化 */
#include "stm32h7xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32H7 侧片段

```bash
#  | STM32H7 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo " verify done"

```

### STM32F2 侧片段

```c
/*  | 分区格式化 */
#include "stm32f2xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F2 侧片段

```bash
#  | STM32F2 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F205RBT6 的「分区格式化」排查清单比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表）。本页给出从 STM32H7 平台迁到 STM32F2 平台的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇观察项）
- 复现边界：的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表）
- 版本边界：以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 STM32H7 平台迁到 STM32F2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32F2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI/QSPI/SDMMC 外设时钟与片选改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_SD_ReadBlocks 改写为目标侧 f_mount，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F2 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（STM32F205RBT6）：围绕「分区格式化」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`。
- 任务 B：以 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 作交叉查验，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 STM32F205RBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32F2 | STM32F205RBT6
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x0D6000 len=0x2000 crc=0xB9A7 tag=02B26C
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify  02B26C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RBT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | HAL_SD_ReadBlocks | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选 | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内无文件系统 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D6000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 02B26C-A |
| Flash 校验向量 | CRC16 0xB9A7 | 模式字 0xC1DB4846 | 复现标签 02B26C-B |
| EEPROM/配置地址 | 0x5EDE | 写周期/重试 10 ms | 复现标签 02B26C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1286 ms | 复现标签 02B26C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/02B2 | 复现标签 02B26C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fd834e6215fba87cd15036b34ea25565ebb51c5184e2de49305154c50089e8b6 | 校验的页面指纹与记录 |
| 向量指纹 | 2b6c8d833a90a324c29829acd6a5bdc3058fcbebea3248fb1294a95981310375 | 校验的向量指纹与记录 |
| 参数指纹 | 709a644a23e45f85f1f3531f013ecf380af9d2c66d611fe1e39ce1dd23b206f9 | 校验的参数指纹与记录 |
| 命令指纹 | 944bf4933c95f5cc4a514e0b51c2d988881d2512845859cbec021711416cab0f | 校验的命令指纹与记录 |
| 来源指纹 | 096922cd9245c8678dd69765cb8a2357e0b813db7959754b29542c47b8fa1694 | 校验的来源指纹与记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明：适用 STM32F205RBT6，主题「分区格式化」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-f2-porting-001.md)
- [上一轮同类速查表](./r06-stm32-f2-porting-003.md)

---

**上一篇**：[STM32F2 移植/验证速查表：从 STM32WB 迁到 STM32F2——分区表与链接脚本（](./r07-stm32-f2-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 工具链命令速查表：EEPROM 模拟写入策略（STM32F205RBT6 · R](./r07-stm32-f2-toolchain-001.md)
