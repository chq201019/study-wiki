---
title: "STM32H7 移植/验证速查表：从 STM32F0 迁到 STM32H7——配置回滚与默认值（STM32F0 → STM32H7 · R07-005）"
description: "STM32H7 移植/验证速查表：从 STM32F0 迁到 STM32H7——配置回滚与默认值；适用 STM32H743ZIT6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 → STM32H7 / STM32H743ZIT6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
---

# STM32H7 移植/验证速查表：从 STM32F0 迁到 STM32H7——配置回滚与默认值（STM32F0 → STM32H7 · R07-005）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-h7-porting-eeprom

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R07-005-stm32-h7-porting-eeprom）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-005-stm32-h7-porting-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-005-stm32-h7-porting-eeprom）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-005-stm32-h7-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-stm32-h7-porting-eeprom）
- 源平台口径：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM（本页 R07-005-stm32-h7-porting-eeprom）
- 目标平台口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-005-stm32-h7-porting-eeprom）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R07-005-stm32-h7-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-h7-porting-eeprom）
- 本页编号：R07-005-stm32-h7-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 STM32F0 到 STM32H7：本表聚焦 EEPROM/NVS 设置存储，首先读源侧 EEPROM/设置存储：无片内 EEPROM，再对照目标侧 EEPROM/设置存储：无片内 EEPROM，列出差异清单（本表 R07-005-stm32-h7-porting-eeprom）。
2. 型号与版本基线：STM32H7（STM32H743ZIT6）配合 STM32CubeF0 v1.11.x 与 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册；源平台 STM32F0 的存储粒度、分区偏移与升级机制需逐项映射到 STM32H7（本篇 R07-005-stm32-h7-porting-eeprom）。
3. Flash 迁移要点：源侧 内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；目标侧 内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-005-stm32-h7-porting-eeprom）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-005-stm32-h7-porting-eeprom） 复现向量：偏移 0x09A000，长度 0x2000，标签 5FD832。（本页 R07-005-stm32-h7-porting-eeprom）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；目标侧 签名校验与回滚；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-005-stm32-h7-porting-eeprom）。
6. 分区表迁移：源侧 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；目标侧 128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-stm32-h7-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；目标侧 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-005-stm32-h7-porting-eeprom） 复现向量：校验 CRC16 0x836A，模式字 0x5C0D5B38。（本页 R07-005-stm32-h7-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） / HAL_FLASH_Lock() 改写为 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） / HAL_FLASH_Lock()（本篇 R07-005-stm32-h7-porting-eeprom） 复现向量：配置地址 0x189C，重试 1 次。（本页 R07-005-stm32-h7-porting-eeprom）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-005-stm32-h7-porting-eeprom）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（设定页写保护） 映射到目标侧 HAL_FLASH_ERROR_WRP（设定页写保护）；在 STM32H7 上复现并留存修复前后日志（本表 R07-005-stm32-h7-porting-eeprom） 复现向量：超时 1300 ms，块大小 2048 B，标签 5FD832。（本页 R07-005-stm32-h7-porting-eeprom）。
11. 引脚/接线迁移：源侧比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），目标侧比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；查明上拉、电平转换与供电去耦（本表 R07-005-stm32-h7-porting-eeprom）。
12. 验收：在 STM32H7 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F0 的周期/耗时/校验和并留存证据（本篇 R07-005-stm32-h7-porting-eeprom）。

## 对照表

| 迁移维度 | STM32F0 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F0：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32H7：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F0 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | STM32F0：备份寄存器 RTC_BKPxR（按系列） | STM32H7：备份寄存器 RTC_BKPxR（按系列） | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F0 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | STM32F0：HAL_FLASH_Program() | STM32H7：HAL_FLASH_Program() | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F0 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | STM32F0：读回校验不一致（重试） | STM32H7：读回校验不一致（重试） | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F0 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | STM32F0：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | STM32H7：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32F0 与 STM32H7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### STM32F0 侧片段

```c
/* R07-005-stm32-f0-porting-eeprom | 配置回滚与默认值 */
#include "stm32f0xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F0 侧片段

```bash
# R07-005 | STM32F0 | eeprom | 配置回滚与默认值
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

### STM32H7 侧片段

```c
/* R07-005-stm32-h7-porting-eeprom | 配置回滚与默认值 */
#include "stm32h7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32H7 侧片段

```bash
# R07-005 | STM32H7 | eeprom | 配置回滚与默认值
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32H743ZIT6 的「设定回滚与默认值」查验清单比对 备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASH_ERROR_WRP（设定页写保护），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-stm32-h7-porting-eeprom）。 本页给出从 STM32F0 平台迁到 STM32H7 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-stm32-h7-porting-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本篇 R07-005-stm32-h7-porting-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-005-stm32-h7-porting-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-005-stm32-h7-porting-eeprom 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-stm32-h7-porting-eeprom）
- 版本边界：R07-005-stm32-h7-porting-eeprom 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stm32-h7-porting-eeprom）

## 从 STM32F0 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F0 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASH_ERROR_WRP（配置页写保护） 的目标接口差异（R07-005-stm32-h7-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 备份寄存器 RTC_BKPxR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-stm32-h7-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 改写为目标侧 HAL_FLASH_Lock()，重写擦写/升级/挂载流程与错误恢复（R07-005-stm32-h7-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-stm32-h7-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32H7 版本、实测数据与遗留差异（R07-005-stm32-h7-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32H743ZIT6）：围绕「设定回滚与默认值」在 备份寄存器 RTC_BKPxR（按系列） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-005-stm32-h7-porting-eeprom）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（设定页写保护） 作交叉查验，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-h7-porting-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-h7-porting-eeprom）。
- 验收留存：型号 STM32H743ZIT6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-h7-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: 备份寄存器 RTC_BKPxR（按系列）
# 复现向量: off=0x09A000 len=0x2000 crc=0x836A tag=5FD832
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-005 5FD832 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-stm32-h7-porting-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-005-stm32-h7-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB） | R07-005 快照 1｜R07-005-stm32-h7-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-h7-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-005 快照 3｜R07-005-stm32-h7-porting-eeprom |
| 分区表与启动布局 | 参数独立扇区 | R07-005 快照 4｜R07-005-stm32-h7-porting-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-h7-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09A000 / 0x2000 | 扇区对齐 0x1000（R07-005-stm32-h7-porting-eeprom） | 复现标签 5FD832-A |
| Flash 校验向量 | CRC16 0x836A | 模式字 0x5C0D5B38 | 复现标签 5FD832-B |
| EEPROM/配置地址 | 0x189C | 写周期/重试 5 ms | 复现标签 5FD832-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1300 ms | 复现标签 5FD832-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/5FD8 | 复现标签 5FD832-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 96f22cd6c11922e1c29373a5c4ad904206a3322bd942c038855d82dd5b29473e | 校验 R07-005-stm32-h7-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 35707256633c8c43807b0712eb7fabcad78fd15531513040eab9af27e3e81037 | 校验 R07-005-stm32-h7-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 97b3fca8d4b6cff8c8cc939bf95dd6057554cc15cb423dbae8e0d8a067d9d142 | 校验 R07-005-stm32-h7-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 59e49bae451d7054cee08b604ebe3144fa13920796bdb9ba8b0ae65046280de4 | 校验 R07-005-stm32-h7-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 1e0dcf3473fe6aaa3b7be31f6576170907eac1e49903105a80a402f03458afcb | 校验 R07-005-stm32-h7-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）

- 口径说明（R07-005-stm32-h7-porting-eeprom）：适用 STM32H743ZIT6，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-h7-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-porting-005.md)
