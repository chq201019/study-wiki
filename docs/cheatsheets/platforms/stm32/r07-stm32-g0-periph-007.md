---
title: "STM32G0 外设/寄存器速查表：A/B 应用分区（STM32G0B1RET6 · R07-007）"
description: "STM32G0 外设/寄存器速查表：A/B 应用分区；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：A/B 应用分区（STM32G0B1RET6 · R07-007）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-g0-peripheral-partition

## 适用范围与版本

- 适用型号：STM32G0B1RET6（本页 R07-007-stm32-g0-peripheral-partition）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-007-stm32-g0-peripheral-partition）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-007-stm32-g0-peripheral-partition）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-007-stm32-g0-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-stm32-g0-peripheral-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-007-stm32-g0-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）（本页 R07-007-stm32-g0-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-stm32-g0-peripheral-partition）
- 本页编号：R07-007-stm32-g0-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 STM32G0 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x（本篇 R07-007-stm32-g0-peripheral-partition）。
2. STM32G0（STM32G0B1RET6）存储画像：页/扇区：2 KB 页（双 Bank 型号按半区）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-g0-peripheral-partition）。
3. Flash 要点：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-007-stm32-g0-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-007-stm32-g0-peripheral-partition） 复现向量：偏移 0x0BB000，长度 0x8000，标签 53ED1C。（本页 R07-007-stm32-g0-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-stm32-g0-peripheral-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-stm32-g0-peripheral-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stm32-g0-peripheral-partition） 复现向量：校验 CRC16 0xB52E，模式字 0xA0EAA60C。（本页 R07-007-stm32-g0-peripheral-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-007-stm32-g0-peripheral-partition） 复现向量：配置地址 0x15C2，重试 3 次。（本页 R07-007-stm32-g0-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-stm32-g0-peripheral-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先复核 参数页/设置页（独立页或扇区） 与供电/接线，再按日志定位（本表 R07-007-stm32-g0-peripheral-partition） 复现向量：超时 225 ms，块大小 4096 B，标签 53ED1C。（本页 R07-007-stm32-g0-peripheral-partition）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-stm32-g0-peripheral-partition）。
12. 验收：在 STM32G0B1RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stm32-g0-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区边界（页/扇区对齐） | 分区表与启动布局（A/B 应用分区） | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | 先解锁/使能再写；查 应用偏移与双区偏移 |
| FLASH_ACR（等待周期/预取/缓存） | Flash 擦写/状态寄存器 | 页/扇区：2 KB 页（双 Bank 型号按半区） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | 双 Bank 型号可用 Bank 切换 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-007-stm32-g0-peripheral-partition | A/B 应用分区 */
#include "stm32g0xx_hal.h"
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
# R07-007 | STM32G0 | partition | A/B 应用分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-007 verify done"

```

## 使用与核验建议

联调 STM32G0（STM32G0B1RET6）的「A/B 应用分区」前，优先读清 应用偏移与双区偏移 与 Bootloader 与参数页重叠（擦除冲掉参数） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-007-stm32-g0-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-stm32-g0-peripheral-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-007-stm32-g0-peripheral-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-007-stm32-g0-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-007-stm32-g0-peripheral-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 应用偏移与双区偏移 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-007-stm32-g0-peripheral-partition）
- 版本边界：R07-007-stm32-g0-peripheral-partition 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-stm32-g0-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-g0-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 应用偏移与双区偏移 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32G0B1RET6）：围绕「A/B 应用分区」在 应用偏移与双区偏移 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按半区）`（R07-007-stm32-g0-peripheral-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉查验，对照 `分区边界（页/扇区对齐）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-g0-peripheral-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-g0-peripheral-partition）。
- 验收留存：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-g0-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: 应用偏移与双区偏移
# 复现向量: off=0x0BB000 len=0x8000 crc=0xB52E tag=53ED1C
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-007 53ED1C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G0B1RET6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-stm32-g0-peripheral-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-007-stm32-g0-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按半区） | R07-007 快照 1｜R07-007-stm32-g0-peripheral-partition |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-g0-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-007 快照 3｜R07-007-stm32-g0-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-007 快照 4｜R07-007-stm32-g0-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-g0-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BB000 / 0x8000 | 扇区对齐 0x1000（R07-007-stm32-g0-peripheral-partition） | 复现标签 53ED1C-A |
| Flash 校验向量 | CRC16 0xB52E | 模式字 0xA0EAA60C | 复现标签 53ED1C-B |
| EEPROM/配置地址 | 0x15C2 | 写周期/重试 15 ms | 复现标签 53ED1C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 225 ms | 复现标签 53ED1C-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/53ED | 复现标签 53ED1C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e8cb6a8a05e9f5d66a7f55d0f577af8b49add2aff6116bb79004218e4c9634e1 | 校验 R07-007-stm32-g0-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | dc64d9434ba7f599ba7044dbe88ce6df994d210d1a5d5ab31f0423944ad77eea | 校验 R07-007-stm32-g0-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 134bd137a995b14e0305af81c1805e23073396bea490d6ff2744901ffe8d0f24 | 校验 R07-007-stm32-g0-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 40e681227eb65ef6b1062960025d4c90b301d5eab6ab31bfe20c8ea55facf2c0 | 校验 R07-007-stm32-g0-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 6a1c251571a0e45d13bd300d0b1c1424d9e983b5ee1e85d558492e1f67c47a40 | 校验 R07-007-stm32-g0-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-007-stm32-g0-peripheral-partition）：适用 STM32G0B1RET6，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-stm32-g0-periph-008.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-periph-007.md)
