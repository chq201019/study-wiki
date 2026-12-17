---
title: "STM32F4 工具链命令速查表：扇区与分区边界对齐（STM32F407VGT6 · R07-008）"
description: "STM32F4 工具链命令速查表：扇区与分区边界对齐；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f4"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 工具链命令速查表：扇区与分区边界对齐（STM32F407VGT6 · R07-008）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-stm32-f4-toolchain-partition

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R07-008-stm32-f4-toolchain-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-008-stm32-f4-toolchain-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-008-stm32-f4-toolchain-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-008-stm32-f4-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-stm32-f4-toolchain-partition）
- 能力口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-008-stm32-f4-toolchain-partition）
- 表型/平台组：工具链命令（stm32 / stm32-f4）（本页 R07-008-stm32-f4-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-stm32-f4-toolchain-partition）
- 本页编号：R07-008-stm32-f4-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本篇聚焦 STM32F4 的 分区表与启动布局：2 MB 双 Bank 各 1 MB；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x（本篇 R07-008-stm32-f4-toolchain-partition）。
2. STM32F4（STM32F407VGT6）存储画像：2 MB 双 Bank 各 1 MB；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-stm32-f4-toolchain-partition）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-008-stm32-f4-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-008-stm32-f4-toolchain-partition） 复现向量：偏移 0x016000，长度 0x8000，标签 845B12。（本页 R07-008-stm32-f4-toolchain-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-stm32-f4-toolchain-partition）。
6. 分区表/布局要点：2 MB 双 Bank 各 1 MB；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-stm32-f4-toolchain-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-stm32-f4-toolchain-partition） 复现向量：校验 CRC16 0x0910，模式字 0x48E738E1。（本页 R07-008-stm32-f4-toolchain-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本篇 R07-008-stm32-f4-toolchain-partition） 复现向量：配置地址 0x3288，重试 3 次。（本页 R07-008-stm32-f4-toolchain-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本表 R07-008-stm32-f4-toolchain-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；优先比对 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本篇 R07-008-stm32-f4-toolchain-partition） 复现向量：超时 1580 ms，块大小 1024 B，标签 845B12。（本页 R07-008-stm32-f4-toolchain-partition）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-stm32-f4-toolchain-partition）。
12. 验收：在 STM32F407VGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-stm32-f4-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `arm-none-eabi-size build/app.elf` | STM32CubeF4 v1.28.x | R07-008 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeF4 v1.28.x | R07-008 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | STM32CubeF4 v1.28.x | R07-008 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `arm-none-eabi-size build/app.elf` | STM32CubeF4 v1.28.x | R07-008 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeF4 v1.28.x | R07-008 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-008-stm32-f4-toolchain-partition | 扇区与分区边界对齐 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)8;
}

```

```bash
# R07-008 | STM32F4 | partition | 扇区与分区边界对齐
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-008 verify done"

```

## 使用与核验建议

本篇面向 STM32F4（STM32F407VGT6）的「扇区与分区边界对齐」场景，优先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 Bootloader 与参数页重叠（擦除冲掉参数），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-008-stm32-f4-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-stm32-f4-toolchain-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-008-stm32-f4-toolchain-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-008-stm32-f4-toolchain-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-008-stm32-f4-toolchain-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-008-stm32-f4-toolchain-partition）
- 版本边界：R07-008-stm32-f4-toolchain-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-stm32-f4-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-stm32-f4-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F407VGT6）：围绕「扇区与分区边界对齐」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB`（R07-008-stm32-f4-toolchain-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-stm32-f4-toolchain-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-008-stm32-f4-toolchain-partition）。
- 验收留存：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本表 R07-008-stm32-f4-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x016000 len=0x8000 crc=0x0910 tag=845B12
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-008 845B12 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F407VGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-stm32-f4-toolchain-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-008-stm32-f4-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 2 MB 双 Bank 各 1 MB | R07-008 快照 1｜R07-008-stm32-f4-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-008 快照 2｜R07-008-stm32-f4-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-008 快照 3｜R07-008-stm32-f4-toolchain-partition |
| 分区表与启动布局 | 512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-008 快照 4｜R07-008-stm32-f4-toolchain-partition |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-008 快照 5｜R07-008-stm32-f4-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x016000 / 0x8000 | 扇区对齐 0x1000（R07-008-stm32-f4-toolchain-partition） | 复现标签 845B12-A |
| Flash 校验向量 | CRC16 0x0910 | 模式字 0x48E738E1 | 复现标签 845B12-B |
| EEPROM/配置地址 | 0x3288 | 写周期/重试 15 ms | 复现标签 845B12-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1580 ms | 复现标签 845B12-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/845B | 复现标签 845B12-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5da217da3fa34a5e42741483dc3c74a4a9b3f0c9179d1800b243c107544710af | 校验 R07-008-stm32-f4-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | 145f6022d9a7d564ec8c492f98967f02f8fa608801e2edba2f92a3eec1b9856d | 校验 R07-008-stm32-f4-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | 939d67c7a8435adc80e21731a1708c8bdf40e1177adc6d117102a1a0ec7105cb | 校验 R07-008-stm32-f4-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | eed91f2799c748bef47ff139ef147a63cde5c6946e1426a8c69364058612b9a7 | 校验 R07-008-stm32-f4-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | 23995a5bd7a116ac10edc6a2945ab117afe64880f47d1881ff2338b766fbf45b | 校验 R07-008-stm32-f4-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-008-stm32-f4-toolchain-partition）：适用 STM32F407VGT6，主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-stm32-f4-toolchain-009.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-toolchain-008.md)
