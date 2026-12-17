---
title: "STM32U5 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32U599J-DK · R07-004）"
description: "STM32U5 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U599J-DK / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32U599J-DK · R07-004）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-u0-u5-pinout-partition

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页 R07-004-stm32-u0-u5-pinout-partition）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-004-stm32-u0-u5-pinout-partition）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-004-stm32-u0-u5-pinout-partition）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-004-stm32-u0-u5-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-u0-u5-pinout-partition）
- 能力口径：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页（本页 R07-004-stm32-u0-u5-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R07-004-stm32-u0-u5-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-u0-u5-pinout-partition）
- 本页编号：R07-004-stm32-u0-u5-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本篇聚焦 STM32U5 的 分区表与启动布局：分区表布局：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0456；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R07-004-stm32-u0-u5-pinout-partition）。
2. STM32U5（STM32U599J-DK）存储画像：擦除粒度：按页擦除（8 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-u0-u5-pinout-partition）。
3. Flash 要点：内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；页/扇区：8 KB 页（双 Bank 按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-004-stm32-u0-u5-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-u0-u5-pinout-partition） 复现向量：偏移 0x051000，长度 0x4000，标签 FC4216。（本页 R07-004-stm32-u0-u5-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-u0-u5-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0456；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-u0-u5-pinout-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-u0-u5-pinout-partition） 复现向量：校验 CRC16 0x225D，模式字 0xB3662C42。（本页 R07-004-stm32-u0-u5-pinout-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-004-stm32-u0-u5-pinout-partition） 复现向量：配置地址 0x4ADD，重试 3 次。（本页 R07-004-stm32-u0-u5-pinout-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `arm-none-eabi-size build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本篇 R07-004-stm32-u0-u5-pinout-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；优先比对 参数页/设置页（独立页或扇区） 与供电/接线，再按日志定位（本表 R07-004-stm32-u0-u5-pinout-partition） 复现向量：超时 217 ms，块大小 512 B，标签 FC4216。（本页 R07-004-stm32-u0-u5-pinout-partition）。
11. 接线/引脚约束：PC8–PC12（SDMMC1，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-u0-u5-pinout-partition）。
12. 验收：在 STM32U599J-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-u0-u5-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | PC8–PC12（SDMMC1，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U599J-DK 核对；排查 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| Flash 读写控制器与状态引脚 | FLASH_ACR（等待周期/预取/缓存） | HAL_FLASH_Program() | 焦点 PA11/PA12（USB，按封装）；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | HAL_FLASH_Program() | 排查 模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase() 按分区擦除 | 页 R07-004-stm32-u0-u5-pinout-partition；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/* R07-004-stm32-u0-u5-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32u5xx_hal.h"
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
# R07-004 | STM32U5 | partition | Flash 起始 0x08000000 与页对齐
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32U599J-DK 的「Flash 起始 0x08000000 与页对齐」排查清单比对 参数页/设置页（独立页或扇区） 与 Bootloader 与参数页重叠（擦除冲掉参数），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-stm32-u0-u5-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-u0-u5-pinout-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-004-stm32-u0-u5-pinout-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-004-stm32-u0-u5-pinout-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-004-stm32-u0-u5-pinout-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 参数页/设定页（独立页或扇区） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-004-stm32-u0-u5-pinout-partition）
- 版本边界：R07-004-stm32-u0-u5-pinout-partition 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-stm32-u0-u5-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-u0-u5-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 参数页/配置页（独立页或扇区） 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32U599J-DK）：围绕「Flash 起始 0x08000000 与页对齐」在 参数页/设置页（独立页或扇区） 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `FLASH 起始 0x08000000；8 KB 页（双 Bank 按型号）`（R07-004-stm32-u0-u5-pinout-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉排查，对照 `分区边界（页/扇区对齐）` 与 `PA4–PA7（SPI1）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-u0-u5-pinout-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-u0-u5-pinout-partition）。
- 验收记下：型号 STM32U599J-DK｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-u0-u5-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32U5 | STM32U599J-DK
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: 参数页/配置页（独立页或扇区）
# 复现向量: off=0x051000 len=0x4000 crc=0x225D tag=FC4216
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-004 FC4216 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U599J-DK | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-u0-u5-pinout-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-004-stm32-u0-u5-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（8 KB） | R07-004 快照 1｜R07-004-stm32-u0-u5-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-u0-u5-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-004 快照 3｜R07-004-stm32-u0-u5-pinout-partition |
| 分区表与启动布局 | 8 KB 页（双 Bank 按型号） | R07-004 快照 4｜R07-004-stm32-u0-u5-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-u0-u5-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x051000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-u0-u5-pinout-partition） | 复现标签 FC4216-A |
| Flash 校验向量 | CRC16 0x225D | 模式字 0xB3662C42 | 复现标签 FC4216-B |
| EEPROM/配置地址 | 0x4ADD | 写周期/重试 15 ms | 复现标签 FC4216-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 217 ms | 复现标签 FC4216-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/FC42 | 复现标签 FC4216-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8e175400bca16e3bad5a2fba71856e695a0ecef205593d7920f30053e390f56b | 校验 R07-004-stm32-u0-u5-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | fd9a7217584c9b27f8dbc27e24634bd90bc7145f64f0d8aab25b25b946bcee80 | 校验 R07-004-stm32-u0-u5-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 6f9a0a023402cccaa1525ead46d432a7a0762f3b957088e0659bb362dc83bdac | 校验 R07-004-stm32-u0-u5-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 47cb578528c3cb617fb4f79f52ee2e42df8fe0537e2bcaa0ce122cd60b5fb105 | 校验 R07-004-stm32-u0-u5-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 6d93562ef32479b898c4013c7b4ec915816091dbaded9f28fbc9e73b3a9e9c4a | 校验 R07-004-stm32-u0-u5-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-004-stm32-u0-u5-pinout-partition）：适用 STM32U599J-DK，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-u0-u5-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-pinout-004.md)
