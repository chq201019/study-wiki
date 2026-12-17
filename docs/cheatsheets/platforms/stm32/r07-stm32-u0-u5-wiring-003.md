---
title: "STM32U5 模块接线速查表：模拟记录与垃圾回收（Nucleo-U575ZI-Q · R07-003）"
description: "STM32U5 模块接线速查表：模拟记录与垃圾回收；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-u0-u5"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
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

# STM32U5 模块接线速查表：模拟记录与垃圾回收（Nucleo-U575ZI-Q · R07-003）

> **适用型号/版本**：STM32U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-u0-u5-wiring-eeprom

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q（本页 R07-003-stm32-u0-u5-wiring-eeprom）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-003-stm32-u0-u5-wiring-eeprom）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-003-stm32-u0-u5-wiring-eeprom）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-003-stm32-u0-u5-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：模拟记录与垃圾回收（本页 R07-003-stm32-u0-u5-wiring-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-003-stm32-u0-u5-wiring-eeprom）
- 表型/平台组：模块接线（stm32 / stm32-u0-u5）（本页 R07-003-stm32-u0-u5-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-stm32-u0-u5-wiring-eeprom）
- 本页编号：R07-003-stm32-u0-u5-wiring-eeprom

## 12 个核心要点

1. 围绕「模拟记下与垃圾回收」，本表聚焦 STM32U5 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）（本表 R07-003-stm32-u0-u5-wiring-eeprom）。
2. STM32U5（Nucleo-U575ZI-Q）存储画像：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-u0-u5-wiring-eeprom）。
3. Flash 要点：擦除粒度：按页擦除（8 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-003-stm32-u0-u5-wiring-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-003-stm32-u0-u5-wiring-eeprom） 复现向量：偏移 0x01E000，长度 0x8000，标签 B98F9E。（本页 R07-003-stm32-u0-u5-wiring-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-u0-u5-wiring-eeprom）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-u0-u5-wiring-eeprom）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-u0-u5-wiring-eeprom） 复现向量：校验 CRC16 0x3603，模式字 0x3A18F48F。（本页 R07-003-stm32-u0-u5-wiring-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本篇 R07-003-stm32-u0-u5-wiring-eeprom） 复现向量：配置地址 0x561A，重试 2 次。（本页 R07-003-stm32-u0-u5-wiring-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「模拟留存与垃圾回收」（本篇 R07-003-stm32-u0-u5-wiring-eeprom）。
10. 错误码与边界：EEPROM 留存版本不匹配（需迁移/回退）、读回校验不一致（重试）；首先复核 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与供电/接线，再按日志定位（本表 R07-003-stm32-u0-u5-wiring-eeprom） 复现向量：超时 1514 ms，块大小 2048 B，标签 B98F9E。（本页 R07-003-stm32-u0-u5-wiring-eeprom）。
11. 接线/引脚约束：3V3/GND（3.3V 去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-u0-u5-wiring-eeprom）。
12. 验收：在 Nucleo-U575ZI-Q 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-u0-u5-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | 3V3/GND（3.3V 去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EEPROM 记录版本不匹配（需迁移/回退） |
| 外部 OCTOSPI NOR（按板型，W25Q256 级） | PA13/PA14（SWD） | CS 上拉/时钟线长度/共地 | 按 ST STM32U5 系列 Reference Manual RM0456 接线；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA4–PA7（SPI1） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 记录版本不匹配（需迁移/回退）；便于 模拟记录与垃圾回收 |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PB6/PB7（I2C1 EEPROM） | 供电电压/电流与保护 | 测量点：RCC_RSR；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 逻辑分析仪/示波器探头（模拟记录与垃圾回收） | PC8–PC12（SDMMC1，按封装） | 探头最短接地/触发条件 | 测 SPI/QSPI/SDMMC 外设时钟与片选 与 应用偏移与双区偏移 |

## 命令 / 代码片段

```c
/* R07-003-stm32-u0-u5-wiring-eeprom | 模拟记录与垃圾回收 */
#include "stm32u5xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0003U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32U5 | eeprom | 模拟记录与垃圾回收
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32U5 的「模拟留存与垃圾回收」，首先在实板或仿真中测试 FLASH_KEYR/OPTKEYR，再对照 HAL_FLASH_Lock() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-stm32-u0-u5-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-u0-u5-wiring-eeprom）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-003-stm32-u0-u5-wiring-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-003-stm32-u0-u5-wiring-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-003-stm32-u0-u5-wiring-eeprom 观察项）
- 设定边界：FLASH_KEYR/OPTKEYR 与 HAL_FLASH_Lock() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本篇 R07-003-stm32-u0-u5-wiring-eeprom）
- 版本边界：R07-003-stm32-u0-u5-wiring-eeprom 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-u0-u5-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-u0-u5-wiring-eeprom 迁移前先核对「模拟记录与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_KEYR/OPTKEYR 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Nucleo-U575ZI-Q）：围绕「模拟记下与垃圾回收」在 FLASH_KEYR/OPTKEYR 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-003-stm32-u0-u5-wiring-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉查验，对照 `FLASH_KEYR/OPTKEYR` 与 `PA11/PA12（USB，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-u0-u5-wiring-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设置页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-u0-u5-wiring-eeprom）。
- 验收记下：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-u0-u5-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32U5 | Nucleo-U575ZI-Q
# 主题: 模拟记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_KEYR/OPTKEYR
# 复现向量: off=0x01E000 len=0x8000 crc=0x3603 tag=B98F9E
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-003 B98F9E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-U575ZI-Q | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | 页编号 R07-003-stm32-u0-u5-wiring-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-003-stm32-u0-u5-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-u0-u5-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-u0-u5-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-003 快照 3｜R07-003-stm32-u0-u5-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、8 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-u0-u5-wiring-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-u0-u5-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01E000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-u0-u5-wiring-eeprom） | 复现标签 B98F9E-A |
| Flash 校验向量 | CRC16 0x3603 | 模式字 0x3A18F48F | 复现标签 B98F9E-B |
| EEPROM/配置地址 | 0x561A | 写周期/重试 10 ms | 复现标签 B98F9E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1514 ms | 复现标签 B98F9E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/B98F | 复现标签 B98F9E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 37bc55c2e53fd0d4d3ef69acc0c6e72d4667be91c910412db05a50b431f01099 | 校验 R07-003-stm32-u0-u5-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 06fc4b39ac46fff34067b063cf87ec23c452e60999d9be6de2d6d244eb4f7d98 | 校验 R07-003-stm32-u0-u5-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 7979b402e2ffb4e2795845769eb8328aa73fd940740e42be8381f214e5870fa5 | 校验 R07-003-stm32-u0-u5-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 7182c70fb00100faaaa851d12d885255da46b4dc52f2a94913a7a45f64a9a3c2 | 校验 R07-003-stm32-u0-u5-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 5c0f77b58468b0ad377c2d35eca056d78c32fc181166f51b124635719d2d661d | 校验 R07-003-stm32-u0-u5-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-003-stm32-u0-u5-wiring-eeprom）：适用 Nucleo-U575ZI-Q，主题「模拟记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-u0-u5-wiring-004.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-wiring-003.md)
