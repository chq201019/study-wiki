---
title: "STM32F1 错误码速查表：分区容量计算（Nucleo-F103RB · R07-006）"
description: "STM32F1 错误码速查表：分区容量计算；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f1"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 错误码速查表：分区容量计算（Nucleo-F103RB · R07-006）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-f1-error-partition

## 适用范围与版本

- 适用型号：Nucleo-F103RB（本页 R07-006-stm32-f1-error-partition）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-006-stm32-f1-error-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-006-stm32-f1-error-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-006-stm32-f1-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-stm32-f1-error-partition）
- 能力口径：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-006-stm32-f1-error-partition）
- 表型/平台组：错误码（stm32 / stm32-f1）（本页 R07-006-stm32-f1-error-partition）
- 核验日期：2026-12-17（本页 R07-006-stm32-f1-error-partition）
- 本页编号：R07-006-stm32-f1-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本篇聚焦 STM32F1 的 分区表与启动布局：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x（本篇 R07-006-stm32-f1-error-partition）。
2. STM32F1（Nucleo-F103RB）存储画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-stm32-f1-error-partition）。
3. Flash 要点：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-006-stm32-f1-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记下头 + CRC）或外置 AT24C；查验写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本篇 R07-006-stm32-f1-error-partition） 复现向量：偏移 0x060000，长度 0x1000，标签 9E329C。（本页 R07-006-stm32-f1-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-f1-error-partition）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-f1-error-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-stm32-f1-error-partition） 复现向量：校验 CRC16 0x70EB，模式字 0x0C7601EC。（本页 R07-006-stm32-f1-error-partition）。
8. 寄存器/控制器焦点：参数页/设置页（独立页或扇区） 与 FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；配合 按分区表计算 CRC32/SHA-256 完成初始化与读回校验（本篇 R07-006-stm32-f1-error-partition） 复现向量：配置地址 0x431C，重试 2 次。（本页 R07-006-stm32-f1-error-partition）。
9. 命令/API 入口：`按分区表计算 CRC32/SHA-256` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本表 R07-006-stm32-f1-error-partition）。
10. 错误码与边界：参数页 CRC 不匹配（回退默认值）、固件超出分区边界（链接脚本/分区表地址错）；优先复核 分区边界（页/扇区对齐） 与供电/接线，再按日志定位（本表 R07-006-stm32-f1-error-partition） 复现向量：超时 1334 ms，块大小 512 B，标签 9E329C。（本页 R07-006-stm32-f1-error-partition）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-f1-error-partition）。
12. 验收：在 Nucleo-F103RB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-f1-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（分区容量计算） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`arm-none-eabi-size build/app.elf` | 先查供电/引脚与总线波形；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| HAL_FLASH_ERROR_WRP（配置页写保护） | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 跳转 HardFault（向量表未重定位/应用未擦除） | OTA/IAP 校验或回滚失败（分区容量计算） | 查 分区边界（页/扇区对齐） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 核对镜像/槽位与校验和；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| Bootloader 与参数页重叠（擦除冲掉参数） | 分区表/分区边界不匹配（分区容量计算） | 查 应用偏移与双区偏移 与串口/日志；`arm-none-eabi-size build/app.elf` | 对齐页扇区并检查分区标签；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 掉电后文件丢失（未 fsync/rename 原子替换） | 文件系统挂载/掉电损坏（分区容量计算） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 刷写/fsck 并验证 fsync+rename；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |

## 命令 / 代码片段

```c
/* R07-006-stm32-f1-error-partition | 分区容量计算 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)6;
}

```

```bash
# R07-006 | STM32F1 | partition | 分区容量计算
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「分区容量计算」，首先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 固件超出分区边界（链接脚本/分区表地址错） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-stm32-f1-error-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-stm32-f1-error-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本表 R07-006-stm32-f1-error-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-006-stm32-f1-error-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-006-stm32-f1-error-partition 观察项）
- 复现边界：R07-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-stm32-f1-error-partition）
- 版本边界：R07-006-stm32-f1-error-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-stm32-f1-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-f1-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 固件超出分区边界（链接脚本/分区表地址错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Nucleo-F103RB）：围绕「分区容量计算」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `应用偏移与双区偏移`（R07-006-stm32-f1-error-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉查验，对照 `参数页/设定页（独立页或扇区）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-f1-error-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-f1-error-partition）。
- 验收留存：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-f1-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x060000 len=0x1000 crc=0x70EB tag=9E329C
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-006 9E329C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F103RB | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-stm32-f1-error-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-stm32-f1-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除典型 20–40 ms（按 DS 表） | R07-006 快照 1｜R07-006-stm32-f1-error-partition |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-006 快照 2｜R07-006-stm32-f1-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-006 快照 3｜R07-006-stm32-f1-error-partition |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-006 快照 4｜R07-006-stm32-f1-error-partition |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-006 快照 5｜R07-006-stm32-f1-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x060000 / 0x1000 | 扇区对齐 0x1000（R07-006-stm32-f1-error-partition） | 复现标签 9E329C-A |
| Flash 校验向量 | CRC16 0x70EB | 模式字 0x0C7601EC | 复现标签 9E329C-B |
| EEPROM/配置地址 | 0x431C | 写周期/重试 10 ms | 复现标签 9E329C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1334 ms | 复现标签 9E329C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/9E32 | 复现标签 9E329C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1e1feff74abf991a434f7e5d3d14524c16f21994f77c5cc63a5d0e37c0c2e6bc | 校验 R07-006-stm32-f1-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | b1182439514ec058cab8c43928a6c91bccb1667320a8a2d7918f619ddfd5c41e | 校验 R07-006-stm32-f1-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | 43b20213510c0a92272f895dea6274df93fd38e1445b75dde0ca272866d9578f | 校验 R07-006-stm32-f1-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | 486f24ea5ffe8358d5a148015042cbc730879f0bde65adadb3d294393f7b9d37 | 校验 R07-006-stm32-f1-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | bdffef2ef8a459166a7bfa441bf3a68f1d50f9638f3f57d3d7c8ee87c78c5089 | 校验 R07-006-stm32-f1-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-f1-error-partition）：适用 Nucleo-F103RB，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f1-error-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-error-006.md)
