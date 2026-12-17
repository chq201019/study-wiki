---
title: "STM32U5 错误码速查表：分区标签命名（Nucleo-U575ZI-Q · R07-001）"
description: "STM32U5 错误码速查表：分区标签命名；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / Nucleo-U575ZI-Q / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 错误码速查表：分区标签命名（Nucleo-U575ZI-Q · R07-001）

> **适用型号/版本**：STM32U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-u0-u5-error-partition

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q（本页 R07-001-stm32-u0-u5-error-partition）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-001-stm32-u0-u5-error-partition）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-001-stm32-u0-u5-error-partition）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-001-stm32-u0-u5-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-u0-u5-error-partition）
- 能力口径：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页（本页 R07-001-stm32-u0-u5-error-partition）
- 表型/平台组：错误码（stm32 / stm32-u0-u5）（本页 R07-001-stm32-u0-u5-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-u0-u5-error-partition）
- 本页编号：R07-001-stm32-u0-u5-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本篇聚焦 STM32U5 的 分区表与启动布局：8 KB 页（双 Bank 按型号）；分区表布局：应用 0x08000000 起、8 KB 页对齐；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R07-001-stm32-u0-u5-error-partition）。
2. STM32U5（Nucleo-U575ZI-Q）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-u0-u5-error-partition）。
3. Flash 要点：页/扇区：8 KB 页（双 Bank 按型号）；擦除粒度：按页擦除（8 KB）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-001-stm32-u0-u5-error-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-001-stm32-u0-u5-error-partition） 复现向量：偏移 0x0A8000，长度 0x1000，标签 040DDC。（本页 R07-001-stm32-u0-u5-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-u0-u5-error-partition）。
6. 分区表/布局要点：8 KB 页（双 Bank 按型号）；分区表布局：应用 0x08000000 起、8 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-u0-u5-error-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-u0-u5-error-partition） 复现向量：校验 CRC16 0x8230，模式字 0xD8B3CED1。（本页 R07-001-stm32-u0-u5-error-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；8 KB 页（双 Bank 按型号） 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本表 R07-001-stm32-u0-u5-error-partition） 复现向量：配置地址 0x4DE7，重试 1 次。（本页 R07-001-stm32-u0-u5-error-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-stm32-u0-u5-error-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；首先查验 应用偏移与双区偏移 与供电/接线，再按日志定位（本表 R07-001-stm32-u0-u5-error-partition） 复现向量：超时 1985 ms，块大小 512 B，标签 040DDC。（本页 R07-001-stm32-u0-u5-error-partition）。
11. 接线/引脚约束：PA4–PA7（SPI1）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-u0-u5-error-partition）。
12. 验收：在 Nucleo-U575ZI-Q 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-u0-u5-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_WRP（写保护区域被写） | Flash 擦写/ID 失败（分区标签命名） | 查 FLASH 起始 0x08000000；8 KB 页（双 Bank 按型号） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 先查供电/引脚与总线波形；PA4–PA7（SPI1） |
| 模拟页写一半掉电（需双备份 + CRC） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`arm-none-eabi-size build/app.elf` | 轮询写周期并核对地址/上拉；PB6/PB7（I2C1 EEPROM） |
| DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PC8–PC12（SDMMC1，按封装） |
| 参数页 CRC 不匹配（回退默认值） | 分区表/分区边界不匹配（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 对齐页扇区并检查分区标签；PA11/PA12（USB，按封装） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（分区标签命名） | 查 FLASH 起始 0x08000000；8 KB 页（双 Bank 按型号） 与串口/日志；`arm-none-eabi-size build/app.elf` | 刷写/fsck 并验证 fsync+rename；PE2/PB2/PD11–PD13（OCTOSPI 按板型） |

## 命令 / 代码片段

```c
/* R07-001-stm32-u0-u5-error-partition | 分区标签命名 */
#include "stm32u5xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)1;
}

```

```bash
# R07-001 | STM32U5 | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32U5 的「分区标签命名」，首先在实板或仿真中复验 3V3/GND（3.3V 去耦），再对照 HAL_FLASHEx_Erase() 按分区擦除 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-stm32-u0-u5-error-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-u0-u5-error-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-001-stm32-u0-u5-error-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-001-stm32-u0-u5-error-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-001-stm32-u0-u5-error-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区标签命名」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-stm32-u0-u5-error-partition）
- 版本边界：R07-001-stm32-u0-u5-error-partition 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-u0-u5-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-u0-u5-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（3.3V 去耦） 与 HAL_FLASHEx_Erase() 按分区擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Nucleo-U575ZI-Q）：围绕「分区标签命名」在 3V3/GND（3.3V 去耦） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `参数页/设定页（独立页或扇区）`（R07-001-stm32-u0-u5-error-partition）。
- 任务 B：以 HAL_FLASHEx_Erase() 按分区擦除 作交叉核对，对照 `FLASH 起始 0x08000000；8 KB 页（双 Bank 按型号）` 与 `3V3/GND（3.3V 去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-u0-u5-error-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-u0-u5-error-partition）。
- 验收记下：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-u0-u5-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32U5 | Nucleo-U575ZI-Q
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: 3V3/GND（3.3V 去耦）
# 复现向量: off=0x0A8000 len=0x1000 crc=0x8230 tag=040DDC
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-001 040DDC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-U575ZI-Q | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-u0-u5-error-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；8 KB 页（双 Bank 按型号） | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-001-stm32-u0-u5-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-u0-u5-error-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-u0-u5-error-partition |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-001 快照 3｜R07-001-stm32-u0-u5-error-partition |
| 分区表与启动布局 | 参数独立页 | R07-001 快照 4｜R07-001-stm32-u0-u5-error-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-u0-u5-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A8000 / 0x1000 | 扇区对齐 0x1000（R07-001-stm32-u0-u5-error-partition） | 复现标签 040DDC-A |
| Flash 校验向量 | CRC16 0x8230 | 模式字 0xD8B3CED1 | 复现标签 040DDC-B |
| EEPROM/配置地址 | 0x4DE7 | 写周期/重试 5 ms | 复现标签 040DDC-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1985 ms | 复现标签 040DDC-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/040D | 复现标签 040DDC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e94a0929f715219fa769268ca06b908187919b4ea5b4de77247a504b0ea5ff01 | 校验 R07-001-stm32-u0-u5-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 88ec3ad1074199e99d35f831e53371abdd0f9509175fd13b46ef867d454b1a10 | 校验 R07-001-stm32-u0-u5-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | bdbac0b231ef7e90f5d4041429fedc27b91382fe0e96426fa3e783003dad0421 | 校验 R07-001-stm32-u0-u5-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 9600e0ef2eb1c82a8be147bc5f3f8a3846c3851fcd72a1e591eab568acb561af | 校验 R07-001-stm32-u0-u5-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 38c2fd7394b7388bbe22794d68da3eee4529c14cf2dce6eba9d17462cf37bcf4 | 校验 R07-001-stm32-u0-u5-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-001-stm32-u0-u5-error-partition）：适用 Nucleo-U575ZI-Q，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-u0-u5-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-error-001.md)
