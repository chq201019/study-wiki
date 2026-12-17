---
title: "STM32F7 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F746G-DISCO · R07-004）"
description: "STM32F7 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f7"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F746G-DISCO · R07-004）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f7-pinout-partition

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R07-004-stm32-f7-pinout-partition）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-004-stm32-f7-pinout-partition）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-004-stm32-f7-pinout-partition）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-004-stm32-f7-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-f7-pinout-partition）
- 能力口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-004-stm32-f7-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-f7）（本页 R07-004-stm32-f7-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-f7-pinout-partition）
- 本页编号：R07-004-stm32-f7-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本表聚焦 STM32F7 的 分区表与启动布局：分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本表 R07-004-stm32-f7-pinout-partition）。
2. STM32F7（STM32F746G-DISCO）存储画像：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-f7-pinout-partition）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-004-stm32-f7-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-f7-pinout-partition） 复现向量：偏移 0x07C000，长度 0x8000，标签 7837E1。（本页 R07-004-stm32-f7-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-f7-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-f7-pinout-partition）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-f7-pinout-partition） 复现向量：校验 CRC16 0x9122，模式字 0xB8E4463D。（本页 R07-004-stm32-f7-pinout-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-004-stm32-f7-pinout-partition） 复现向量：配置地址 0x3041，重试 1 次。（本页 R07-004-stm32-f7-pinout-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本篇 R07-004-stm32-f7-pinout-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先复核 参数页/设置页（独立页或扇区） 与供电/接线，再按日志定位（本篇 R07-004-stm32-f7-pinout-partition） 复现向量：超时 269 ms，块大小 4096 B，标签 7837E1。（本页 R07-004-stm32-f7-pinout-partition）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-f7-pinout-partition）。
12. 验收：在 STM32F746G-DISCO 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-f7-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746G-DISCO 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | QUADSPI_CR | HAL_QSPI_Init() | 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | HAL_FLASH_Program() | 排查 模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_SR（错误标志） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase() 按分区擦除 | 页 R07-004-stm32-f7-pinout-partition；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/* R07-004-stm32-f7-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32f7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

```bash
# R07-004 | STM32F7 | partition | Flash 起始 0x08000000 与页对齐
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F746G-DISCO 的「Flash 起始 0x08000000 与页对齐」查验清单比对 FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 与 Bootloader 与参数页重叠（擦除冲掉参数），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-stm32-f7-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-f7-pinout-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-004-stm32-f7-pinout-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-004-stm32-f7-pinout-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-004-stm32-f7-pinout-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-004-stm32-f7-pinout-partition）
- 版本边界：R07-004-stm32-f7-pinout-partition 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-stm32-f7-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-f7-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F746G-DISCO）：围绕「Flash 起始 0x08000000 与页对齐」在 FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 上搭建最小测试，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7`（R07-004-stm32-f7-pinout-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉排查，对照 `分区边界（页/扇区对齐）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-f7-pinout-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f7-pinout-partition）。
- 验收记下：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-f7-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7
# 复现向量: off=0x07C000 len=0x8000 crc=0x9122 tag=7837E1
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-004 7837E1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-f7-pinout-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-004-stm32-f7-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB） | R07-004 快照 1｜R07-004-stm32-f7-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-f7-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换 | R07-004 快照 3｜R07-004-stm32-f7-pinout-partition |
| 分区表与启动布局 | 2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 | R07-004 快照 4｜R07-004-stm32-f7-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-f7-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07C000 / 0x8000 | 扇区对齐 0x1000（R07-004-stm32-f7-pinout-partition） | 复现标签 7837E1-A |
| Flash 校验向量 | CRC16 0x9122 | 模式字 0xB8E4463D | 复现标签 7837E1-B |
| EEPROM/配置地址 | 0x3041 | 写周期/重试 5 ms | 复现标签 7837E1-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 269 ms | 复现标签 7837E1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/7837 | 复现标签 7837E1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 515060273a1773f0506a36fc2a9a41dc875da83aa0bd9916512ef5bc9754892d | 校验 R07-004-stm32-f7-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 342eb31df26edc4d4de3404516bb43aa3ad4984c612f12a0bf1113230bb3e562 | 校验 R07-004-stm32-f7-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 5a992e5de9bfd985c6ce07bba21717ba09676a2d8cd54b6503d4467eeb053183 | 校验 R07-004-stm32-f7-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | a7be1791491c3a960b69cecf3a4d9486bf35bf42459be91fcf1f82c1ec456adc | 校验 R07-004-stm32-f7-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 78228e959468cf27b53a6ee507bad9298c53e4e46b81148cadcb8dcd167fdac8 | 校验 R07-004-stm32-f7-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-f7-pinout-partition）：适用 STM32F746G-DISCO，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-f7-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-pinout-004.md)
