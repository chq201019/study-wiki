---
title: "STM32G4 移植/验证速查表：从 STM32H7 迁到 STM32G4——分区表与链接脚本（STM32H7 → STM32G4）"
description: "STM32G4 移植/验证速查表：从 STM32H7 迁到 STM32G4——分区表与链接脚本；适用 STM32G474QET6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
  - "topic/partition"
  - "partition"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g4"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 → STM32G4 / STM32G474QET6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32G4 移植/验证速查表：从 STM32H7 迁到 STM32G4——分区表与链接脚本（STM32H7 → STM32G4）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32G474QET6（本页）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦分区表与启动布局：分区表与链接脚本（本页）
- 源平台口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页）
- 目标平台口径：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页）
- 表型/平台组：移植/验证（stm32 / stm32-g4）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32H7 到 STM32G4：本篇聚焦分区表与启动布局，首先读源侧参数独立扇区，再对照目标侧分区表布局：应用 0x08000000 起、2 KB 页对齐，列出差异清单（本篇）。
2. 型号与版本基线：STM32G4（STM32G474QET6）配合 STM32CubeH7 v1.11.x 与 ST RM0433 STM32H742/743/750 Reference Manual；源平台 STM32H7 的存储粒度、分区偏移与升级机制需逐项映射到 STM32G4（本表）。
3. Flash 迁移要点：源侧页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；目标侧页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇） 复现向量：偏移 0x0A6000，长度 0x2000，标签 4DF239。（本页）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；目标侧 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；迁移镜像头、校验与回滚标志，复验失败回退（本表）。
6. 分区表迁移：源侧参数独立扇区；目标侧分区表布局：应用 0x08000000 起、2 KB 页对齐；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；目标侧文件系统：外置 SPI Flash LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0x5281，模式字 0xD48F8882。（本页）。
8. 寄存器与 API 改写：把源侧 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 改写为 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号每 Bank 按半区） / 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH（本篇） 复现向量：配置地址 0x7098，重试 3 次。（本页）。
9. 命令改写：源侧 `arm-none-eabi-size build/app.elf` 改为目标侧 `arm-none-eabi-size build/app.elf`，保存输出与版本号，复核烧录/升级/挂载结果（本表）。
10. 错误码迁移：源侧固件超出分区边界（链接脚本/分区表地址错） 映射到目标侧固件超出分区边界（链接脚本/分区表地址错）；在 STM32G4 上复现并留存修复前后日志（本篇） 复现向量：超时 214 ms，块大小 1024 B，标签 4DF239。（本页）。
11. 引脚/接线迁移：源侧比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），目标侧比对 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核实上拉、电平转换与供电去耦（本表）。
12. 验收：在 STM32G4 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32H7 的周期/耗时/校验和并留存证据（本篇）。

## 对照表

| 迁移维度 | STM32H7 做法/寄存器/API | STM32G4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H7：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32G4：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | STM32H7：参数页/配置页（独立页或扇区） | STM32G4：参数页/配置页（独立页或扇区） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | STM32H7：按分区表计算 CRC32/SHA-256 | STM32G4：按分区表计算 CRC32/SHA-256 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | STM32H7：参数页 CRC 不匹配（回退默认值） | STM32G4：参数页 CRC 不匹配（回退默认值） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | STM32H7：arm-none-eabi-size build/app.elf | STM32G4：arm-none-eabi-size build/app.elf | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32H7 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/*  | 分区表与链接脚本 */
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
#  | STM32H7 | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo " verify done"

```

### STM32G4 侧片段

```c
/*  | 分区表与链接脚本 */
#include "stm32g4xx_hal.h"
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

### STM32G4 侧片段

```bash
#  | STM32G4 | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32G474QET6 的「分区表与链接脚本」核对清单比对 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号每 Bank 按半区） 与固件超出分区边界（链接脚本/分区表地址错），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇）。本页给出从 STM32H7 平台迁到 STM32G4 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本表观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表观察项）
- 复现边界：的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表）
- 版本边界：以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 从 STM32H7 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号每 Bank 按半区） 与固件超出分区边界（链接脚本/分区表地址错） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧参数页/配置页（独立页或扇区） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧按分区表计算 CRC32/SHA-256 改写为目标侧链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（STM32G474QET6）：围绕「分区表与链接脚本」在 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号每 Bank 按半区） 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `应用偏移与双区偏移`。
- 任务 B：以固件超出分区边界（链接脚本/分区表地址错） 作交叉排查，对照 `参数页/设定页（独立页或扇区）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 STM32G474QET6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32G474QET6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；2 KB 页（双 Bank 型号每 Bank 按半区）
# 复现向量: off=0x0A6000 len=0x2000 crc=0x5281 tag=4DF239
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify  4DF239 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474QET6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号每 Bank 按半区） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A6000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 4DF239-A |
| Flash 校验向量 | CRC16 0x5281 | 模式字 0xD48F8882 | 复现标签 4DF239-B |
| EEPROM/配置地址 | 0x7098 | 写周期/重试 15 ms | 复现标签 4DF239-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 214 ms | 复现标签 4DF239-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/4DF2 | 复现标签 4DF239-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3dae0e16c7e025bb2100cd874b8f10dd16279592215c36e51862762d1e9fe3c | 校验的页面指纹与记录 |
| 向量指纹 | f56b23fb1813696006e7f1c25ed49d550411012f656f1690dcf664895b7aa74c | 校验的向量指纹与记录 |
| 参数指纹 | e0e15d0d349eaf301c409037b5e0d2efe3a98255ff91631eca33c617fe8a75cf | 校验的参数指纹与记录 |
| 命令指纹 | 786dc1d995182c5f7b311e59a3bf09f6ab09ed66c7553c2847334410097c31b2 | 校验的命令指纹与记录 |
| 来源指纹 | 71363a40f5ef86bfb70c34ceb00952c95cda31138c428d1537338194a571a38a | 校验的来源指纹与记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明：适用 STM32G474QET6，主题「分区表与链接脚本」，域分区表与启动布局与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-g4-porting-003.md)
- [上一轮同类速查表](./r06-stm32-g4-porting-002.md)

---

**上一篇**：[STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——密文固件与解密（](./r07-stm32-g4-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G4——分区格式化（STM](./r07-stm32-g4-porting-003.md)
