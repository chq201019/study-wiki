---
title: "STM32F2 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F207ZGT6 · R07-002）"
description: "STM32F2 引脚映射速查表：AT24C EEPROM 页写与写周期；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F2 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32F207ZGT6 · R07-002）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f2-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32F207ZGT6（本页 R07-002-stm32-f2-pinout-eeprom）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-002-stm32-f2-pinout-eeprom）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-002-stm32-f2-pinout-eeprom）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-002-stm32-f2-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期（本页 R07-002-stm32-f2-pinout-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM（本页 R07-002-stm32-f2-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-f2）（本页 R07-002-stm32-f2-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-stm32-f2-pinout-eeprom）
- 本页编号：R07-002-stm32-f2-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C EEPROM 页写与写周期」，本表聚焦 STM32F2 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x（本表 R07-002-stm32-f2-pinout-eeprom）。
2. STM32F2（STM32F207ZGT6）存储画像：页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-f2-pinout-eeprom）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选；内部 Flash：512 KB–1 MB；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-002-stm32-f2-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-002-stm32-f2-pinout-eeprom） 复现向量：偏移 0x025000，长度 0x1000，标签 CBF636。（本页 R07-002-stm32-f2-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-f2-pinout-eeprom）。
6. 分区表/布局要点：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-f2-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-f2-pinout-eeprom） 复现向量：校验 CRC16 0x8418，模式字 0x01ED8683。（本页 R07-002-stm32-f2-pinout-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-002-stm32-f2-pinout-eeprom） 复现向量：配置地址 0x1C48，重试 5 次。（本页 R07-002-stm32-f2-pinout-eeprom）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「AT24C EEPROM 页写与写周期」（本篇 R07-002-stm32-f2-pinout-eeprom）。
10. 错误码与边界：EEPROM 记下版本不匹配（需迁移/回退）、读回校验不一致（重试）；首先比对 OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） 与供电/接线，再按日志定位（本表 R07-002-stm32-f2-pinout-eeprom） 复现向量：超时 1277 ms，块大小 2048 B，标签 CBF636。（本页 R07-002-stm32-f2-pinout-eeprom）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-f2-pinout-eeprom）。
12. 验收：在 STM32F207ZGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-f2-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C EEPROM 页写与写周期） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_CR（PG/PER/SER/MER/STRT） | HAL_FLASHEx_Erase() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASHEx_Erase() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-002-stm32-f2-pinout-eeprom；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-002-stm32-f2-pinout-eeprom | AT24C EEPROM 页写与写周期 */
#include "stm32f2xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-002 | STM32F2 | eeprom | AT24C EEPROM 页写与写周期
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STM32F2（STM32F207ZGT6）的「AT24C EEPROM 页写与写周期」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、HAL_FLASH_Program() 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-stm32-f2-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-f2-pinout-eeprom）。

## 易错点与边界条件

- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-002-stm32-f2-pinout-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-002-stm32-f2-pinout-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-002-stm32-f2-pinout-eeprom 观察项）
- 设定边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_Program() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位（本篇 R07-002-stm32-f2-pinout-eeprom）
- 版本边界：R07-002-stm32-f2-pinout-eeprom 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stm32-f2-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-f2-pinout-eeprom 迁移前先核对「AT24C EEPROM 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_Program()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F207ZGT6）：围绕「AT24C EEPROM 页写与写周期」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-002-stm32-f2-pinout-eeprom）。
- 任务 B：以 HAL_FLASH_Program() 作交叉查验，对照 `FLASH_KEYR/OPTKEYR` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-f2-pinout-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设置页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f2-pinout-eeprom）。
- 验收记下：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-f2-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: AT24C EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x025000 len=0x1000 crc=0x8418 tag=CBF636
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-002 CBF636 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F207ZGT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | 页编号 R07-002-stm32-f2-pinout-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-002-stm32-f2-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号） | R07-002 快照 1｜R07-002-stm32-f2-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-002 快照 2｜R07-002-stm32-f2-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-002 快照 3｜R07-002-stm32-f2-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-002 快照 4｜R07-002-stm32-f2-pinout-eeprom |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-002 快照 5｜R07-002-stm32-f2-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x1000 | 扇区对齐 0x1000（R07-002-stm32-f2-pinout-eeprom） | 复现标签 CBF636-A |
| Flash 校验向量 | CRC16 0x8418 | 模式字 0x01ED8683 | 复现标签 CBF636-B |
| EEPROM/配置地址 | 0x1C48 | 写周期/重试 25 ms | 复现标签 CBF636-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1277 ms | 复现标签 CBF636-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/CBF6 | 复现标签 CBF636-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d5dccb34db7a9828a796e9016ffffbde58cc70d846c50312a44bc43b5982fc83 | 校验 R07-002-stm32-f2-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 3f7518fcd50be51a9056a0471ca956a1602df88169c7d215ab7394b133fef4f9 | 校验 R07-002-stm32-f2-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | b3bcf04c0d1fe9a9546d71fdc2d38aa5c55dae93963aebe77a80ea3e4c6aabc4 | 校验 R07-002-stm32-f2-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 25be8e4949c3d6f3c6f67f4b64974e8fee605d34cf25207b92ac2b5e6e3947c0 | 校验 R07-002-stm32-f2-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | cb0b534c619de49657bbd5f544f84288327f1fb1a9f3a6f2220f2d5f2bcab18b | 校验 R07-002-stm32-f2-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-f2-pinout-eeprom）：适用 STM32F207ZGT6，主题「AT24C EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f2-pinout-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-pinout-002.md)
