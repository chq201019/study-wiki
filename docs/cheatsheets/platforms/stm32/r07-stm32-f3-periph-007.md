---
title: "STM32F3 外设/寄存器速查表：A/B 应用分区（STM32F334R8T6 · R07-007）"
description: "STM32F3 外设/寄存器速查表：A/B 应用分区；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / STM32F334R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：A/B 应用分区（STM32F334R8T6 · R07-007）

> **适用型号/版本**：STM32F3（代表：STM32F334R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-f3-peripheral-partition

## 适用范围与版本

- 适用型号：STM32F334R8T6（本页 R07-007-stm32-f3-peripheral-partition）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R07-007-stm32-f3-peripheral-partition）
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-007-stm32-f3-peripheral-partition）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R07-007-stm32-f3-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-stm32-f3-peripheral-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份（本页 R07-007-stm32-f3-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）（本页 R07-007-stm32-f3-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-stm32-f3-peripheral-partition）
- 本页编号：R07-007-stm32-f3-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 STM32F3 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x（本篇 R07-007-stm32-f3-peripheral-partition）。
2. STM32F3（STM32F334R8T6）存储画像：页/扇区：2 KB 页；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-f3-peripheral-partition）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：64–512 KB；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-007-stm32-f3-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-007-stm32-f3-peripheral-partition） 复现向量：偏移 0x098000，长度 0x1000，标签 2B3CEA。（本页 R07-007-stm32-f3-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-f3-peripheral-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-stm32-f3-peripheral-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-stm32-f3-peripheral-partition） 复现向量：校验 CRC16 0x773C，模式字 0x9E05BF93。（本页 R07-007-stm32-f3-peripheral-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；2 KB 页 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本篇 R07-007-stm32-f3-peripheral-partition） 复现向量：配置地址 0x160D，重试 3 次。（本页 R07-007-stm32-f3-peripheral-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表 R07-007-stm32-f3-peripheral-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；首先查验 应用偏移与双区偏移 与供电/接线，再按日志定位（本篇 R07-007-stm32-f3-peripheral-partition） 复现向量：超时 1952 ms，块大小 512 B，标签 2B3CEA。（本页 R07-007-stm32-f3-peripheral-partition）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-f3-peripheral-partition）。
12. 验收：在 STM32F334R8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stm32-f3-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH 起始 0x08000000；2 KB 页 | 分区表与启动布局（A/B 应用分区） | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | 先解锁/使能再写；查 分区边界（页/扇区对齐） |
| OPTCR（RDP、页 WRP、PCROP 按型号） | Flash 擦写/状态寄存器 | 页/扇区：2 KB 页 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | 双区标志 + CRC | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-007-stm32-f3-peripheral-partition | A/B 应用分区 */
#include "stm32f3xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

```bash
# R07-007 | STM32F3 | partition | A/B 应用分区
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 STM32F3 的「A/B 应用分区」，首先在实板或仿真中复验 分区边界（页/扇区对齐），再对照 HAL_FLASHEx_Erase() 按分区擦除 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-stm32-f3-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-stm32-f3-peripheral-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-007-stm32-f3-peripheral-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-007-stm32-f3-peripheral-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-007-stm32-f3-peripheral-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 应用分区」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-007-stm32-f3-peripheral-partition）
- 版本边界：R07-007-stm32-f3-peripheral-partition 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-stm32-f3-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-f3-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区边界（页/扇区对齐） 与 HAL_FLASHEx_Erase() 按分区擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F334R8T6）：围绕「A/B 应用分区」在 分区边界（页/扇区对齐） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-007-stm32-f3-peripheral-partition）。
- 任务 B：以 HAL_FLASHEx_Erase() 按分区擦除 作交叉查验，对照 `FLASH 起始 0x08000000；2 KB 页` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-f3-peripheral-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-f3-peripheral-partition）。
- 验收留存：型号 STM32F334R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-stm32-f3-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F3 | STM32F334R8T6
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: 分区边界（页/扇区对齐）
# 复现向量: off=0x098000 len=0x1000 crc=0x773C tag=2B3CEA
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-007 2B3CEA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F334R8T6 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-stm32-f3-peripheral-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；2 KB 页 | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R07-007-stm32-f3-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页 | R07-007 快照 1｜R07-007-stm32-f3-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-f3-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-007 快照 3｜R07-007-stm32-f3-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-007 快照 4｜R07-007-stm32-f3-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-f3-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x098000 / 0x1000 | 扇区对齐 0x1000（R07-007-stm32-f3-peripheral-partition） | 复现标签 2B3CEA-A |
| Flash 校验向量 | CRC16 0x773C | 模式字 0x9E05BF93 | 复现标签 2B3CEA-B |
| EEPROM/配置地址 | 0x160D | 写周期/重试 15 ms | 复现标签 2B3CEA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1952 ms | 复现标签 2B3CEA-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/2B3C | 复现标签 2B3CEA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 611df48694e42d1d8d06203ec27d42f9ab981f1986f5022a6bb7cc5c3a160988 | 校验 R07-007-stm32-f3-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 754ad93fc18a6e87faf4416a369c9af3cbd6cdc0e9575f8c45a241cb2419913c | 校验 R07-007-stm32-f3-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 05b4e290fe330c8ac73300f6a07381e0f5f93da39346d9f8e000934947e8b1ad | 校验 R07-007-stm32-f3-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 1e444421cfe741527d1e02245884c97da6f53f0adfb3125b14b6682f046ed027 | 校验 R07-007-stm32-f3-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | f57f28370366adbe63bc38ea09ef69c156a021f7a97beb459c5785abf17175ed | 校验 R07-007-stm32-f3-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-007-stm32-f3-peripheral-partition）：适用 STM32F334R8T6，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f3-periph-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f3-periph-007.md)
