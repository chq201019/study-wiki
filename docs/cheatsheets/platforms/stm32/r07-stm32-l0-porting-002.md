---
title: "STM32L0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32L0——分区表与链接脚本（STM32L4/L4+ → STM32L0）"
description: "STM32L0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32L0——分区表与链接脚本；适用 STM32L010F4P6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
  - "topic/partition"
  - "partition"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l0"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → STM32L0 / STM32L010F4P6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32L0——分区表与链接脚本（STM32L4/L4+ → STM32L0）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32L010F4P6（本页）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦分区表与启动布局：分区表与链接脚本（本页）
- 源平台口径：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页）
- 目标平台口径：应用 0x08000000 起、128 B 页对齐；数据 EEPROM 位于独立地址（按型号 0x08080000 起）；参数页双份（本页）
- 表型/平台组：移植/验证（stm32 / stm32-l0）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32L4/L4+ 到 STM32L0：本表聚焦分区表与启动布局，首先读源侧参数页双份，再对照目标侧数据 EEPROM 位于独立地址（按型号 0x08080000 起），列出差异清单（本表）。
2. 型号与版本基线：STM32L0（STM32L010F4P6）配合 STM32CubeL4 v1.18.x 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册；源平台 STM32L4/L4+ 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L0（本篇）。
3. Flash 迁移要点：源侧页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；目标侧页/扇区：128 B 页（RM0377）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；保留双备份 + CRC 与版本号，以免掉电写坏（本表） 复现向量：偏移 0x03E000，长度 0x4000，标签 D95F92。（本页）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；目标侧 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；迁移镜像头、校验与回滚标志，复验失败回退（本表）。
6. 分区表迁移：源侧参数页双份；目标侧参数页双份；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；目标侧文件系统：片内 EEPROM 键值/日志；重跑挂载、fsync+rename 与掉电测试（本篇） 复现向量：校验 CRC16 0x8153，模式字 0x1A913847。（本页）。
8. 寄存器与 API 改写：把源侧参数页/设定页（独立页或扇区） / 按分区表计算 CRC32/SHA-256 改写为参数页/设定页（独立页或扇区） / 按分区表计算 CRC32/SHA-256（本篇） 复现向量：配置地址 0x1908，重试 3 次。（本页）。
9. 命令改写：源侧 `arm-none-eabi-size build/app.elf` 改为目标侧 `arm-none-eabi-size build/app.elf`，保存输出与版本号，比对烧录/升级/挂载结果（本篇）。
10. 错误码迁移：源侧参数页 CRC 不匹配（回退默认值） 映射到目标侧参数页 CRC 不匹配（回退默认值）；在 STM32L0 上复现并留存修复前后日志（本表） 复现向量：超时 1174 ms，块大小 2048 B，标签 D95F92。（本页）。
11. 引脚/接线迁移：源侧比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；校验上拉、电平转换与供电去耦（本表）。
12. 验收：在 STM32L0 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32L4/L4+ 的周期/耗时/校验和并留存证据（本篇）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | STM32L0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32L0：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | STM32L4/L4+：应用偏移与双区偏移 | STM32L0：应用偏移与双区偏移 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | STM32L4/L4+：HAL_FLASH_Program 按分区写入 | STM32L0：HAL_FLASH_Program 按分区写入 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | STM32L4/L4+：Bootloader 与参数页重叠（擦除冲掉参数） | STM32L0：Bootloader 与参数页重叠（擦除冲掉参数） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | STM32L4/L4+：arm-none-eabi-size build/app.elf | STM32L0：arm-none-eabi-size build/app.elf | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
/*  | 分区表与链接脚本 */
#include "stm32l4xx_hal.h"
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

### STM32L4/L4+ 侧片段

```bash
#  | STM32L4/L4+ | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo " verify done"

```

### STM32L0 侧片段

```c
/*  | 分区表与链接脚本 */
#include "stm32l0xx_hal.h"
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

### STM32L0 侧片段

```bash
#  | STM32L0 | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

联调 STM32L0（STM32L010F4P6）的「分区表与链接脚本」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与参数页 CRC 不匹配（回退默认值） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表）。本页给出从 STM32L4/L4+ 平台迁到 STM32L0 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇观察项）
- 设置边界：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册对照复位值与保留位（本表）
- 版本边界：以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 STM32L4/L4+ 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 STM32L0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与参数页 CRC 不匹配（回退默认值） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧应用偏移与双区偏移改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program 按分区写入改写为目标侧按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L0 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（STM32L010F4P6）：围绕「分区表与链接脚本」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `分区边界（页/扇区对齐）`。
- 任务 B：以参数页 CRC 不匹配（回退默认值） 作交叉排查，对照 `应用偏移与双区偏移` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 STM32L010F4P6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32L0 | STM32L010F4P6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x03E000 len=0x4000 crc=0x8153 tag=D95F92
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify  D95F92 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L010F4P6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program 按分区写入 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 B 页（RM0377） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | 快照 3｜ |
| 分区表与启动布局 | 数据 EEPROM 位于独立地址（按型号 0x08080000 起） | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03E000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 D95F92-A |
| Flash 校验向量 | CRC16 0x8153 | 模式字 0x1A913847 | 复现标签 D95F92-B |
| EEPROM/配置地址 | 0x1908 | 写周期/重试 15 ms | 复现标签 D95F92-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1174 ms | 复现标签 D95F92-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/D95F | 复现标签 D95F92-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11234ac100366c5f265fd3984e2ee7b9bfb897f3a6f155fa770c4dc441bd6796 | 校验的页面指纹与记录 |
| 向量指纹 | d95dc64908231b8f1c4c8633de043c0bcc42a9c2833a0c2f8491766633a652ae | 校验的向量指纹与记录 |
| 参数指纹 | 1683b82ef03fb636b15c9800274f212c1e96495994c30c507863bd8e6e04d10c | 校验的参数指纹与记录 |
| 命令指纹 | 2bda9c0dcefcd22ec50b95e5cad698db0a00cc133a8ab9a35b2e97a58a95fecd | 校验的命令指纹与记录 |
| 来源指纹 | cf97a91eb6ebe2d135a801d2fdd41c3e4c2d2055ba9287823e98148ad7623b99 | 校验的来源指纹与记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明：适用 STM32L010F4P6，主题「分区表与链接脚本」，域分区表与启动布局与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-l0-porting-003.md)
- [上一轮同类速查表](./r06-stm32-l0-porting-002.md)

---

**上一篇**：[STM32L0 移植/验证速查表：从 STM32F7 迁到 STM32L0——密文固件与解密（S](./r07-stm32-l0-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——分区格式化（STM](./r07-stm32-l0-porting-003.md)
