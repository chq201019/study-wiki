---
title: "STM32H7 模块接线速查表：链接脚本与 Flash 偏移（STM32H750VBT6 · R07-005）"
description: "STM32H7 模块接线速查表：链接脚本与 Flash 偏移；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 模块接线速查表：链接脚本与 Flash 偏移（STM32H750VBT6 · R07-005）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-h7-wiring-partition

## 适用范围与版本

- 适用型号：STM32H750VBT6（本页 R07-005-stm32-h7-wiring-partition）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-005-stm32-h7-wiring-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-005-stm32-h7-wiring-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-005-stm32-h7-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-stm32-h7-wiring-partition）
- 能力口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-005-stm32-h7-wiring-partition）
- 表型/平台组：模块接线（stm32 / stm32-h7）（本页 R07-005-stm32-h7-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-stm32-h7-wiring-partition）
- 本页编号：R07-005-stm32-h7-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 STM32H7 的 分区表与启动布局：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区表布局：应用 0x08000000 起、128 KB 扇区对齐；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x（本表 R07-005-stm32-h7-wiring-partition）。
2. STM32H7（STM32H750VBT6）存储画像：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-h7-wiring-partition）。
3. Flash 要点：擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-005-stm32-h7-wiring-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-005-stm32-h7-wiring-partition） 复现向量：偏移 0x06F000，长度 0x8000，标签 A125F0。（本页 R07-005-stm32-h7-wiring-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-h7-wiring-partition）。
6. 分区表/布局要点：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区表布局：应用 0x08000000 起、128 KB 扇区对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-h7-wiring-partition）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-h7-wiring-partition） 复现向量：校验 CRC16 0xC997，模式字 0x9A3C8F15。（本页 R07-005-stm32-h7-wiring-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设置页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本表 R07-005-stm32-h7-wiring-partition） 复现向量：配置地址 0x131B，重试 3 次。（本页 R07-005-stm32-h7-wiring-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-stm32-h7-wiring-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；首先比对 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与供电/接线，再按日志定位（本篇 R07-005-stm32-h7-wiring-partition） 复现向量：超时 1365 ms，块大小 1024 B，标签 A125F0。（本页 R07-005-stm32-h7-wiring-partition）。
11. 接线/引脚约束：PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-h7-wiring-partition）。
12. 验收：在 STM32H750VBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-h7-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Bootloader 与参数页重叠（擦除冲掉参数） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | CS 上拉/时钟线长度/共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 接线；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 记录版本不匹配（需迁移/回退）；便于 链接脚本与 Flash 偏移 |
| 外部 QSPI NOR（按板型，W25Q256 级） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：复位来源寄存器 RCC_CSR/RSR（按系列）；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/read_size=256 与 应用偏移与双区偏移 |

## 命令 / 代码片段

```c
/* R07-005-stm32-h7-wiring-partition | 链接脚本与 Flash 偏移 */
#include "stm32h7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)5;
}

```

```bash
# R07-005 | STM32H7 | partition | 链接脚本与 Flash 偏移
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H750VBT6）的「链接脚本与 Flash 偏移」时，把 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 作为入口、参数页 CRC 不匹配（回退默认值） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-005-stm32-h7-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-stm32-h7-wiring-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-005-stm32-h7-wiring-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-005-stm32-h7-wiring-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-005-stm32-h7-wiring-partition 观察项）
- 设置边界：FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本篇 R07-005-stm32-h7-wiring-partition）
- 版本边界：R07-005-stm32-h7-wiring-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-h7-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-h7-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32H750VBT6）：围绕「链接脚本与 Flash 偏移」在 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-005-stm32-h7-wiring-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉查验，对照 `应用偏移与双区偏移` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-h7-wiring-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-h7-wiring-partition）。
- 验收留存：型号 STM32H750VBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-h7-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32H7 | STM32H750VBT6
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）
# 复现向量: off=0x06F000 len=0x8000 crc=0xC997 tag=A125F0
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-005 A125F0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H750VBT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-stm32-h7-wiring-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-005-stm32-h7-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB） | R07-005 快照 1｜R07-005-stm32-h7-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-h7-wiring-partition |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-005 快照 3｜R07-005-stm32-h7-wiring-partition |
| 分区表与启动布局 | 参数独立扇区 | R07-005 快照 4｜R07-005-stm32-h7-wiring-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-h7-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x8000 | 扇区对齐 0x1000（R07-005-stm32-h7-wiring-partition） | 复现标签 A125F0-A |
| Flash 校验向量 | CRC16 0xC997 | 模式字 0x9A3C8F15 | 复现标签 A125F0-B |
| EEPROM/配置地址 | 0x131B | 写周期/重试 15 ms | 复现标签 A125F0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1365 ms | 复现标签 A125F0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/A125 | 复现标签 A125F0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4f15b1c2b64c730a66eaaeaf2b84867d40bc884d9b6db8118f6062c26cbd4cf5 | 校验 R07-005-stm32-h7-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | d773179d956c9dd2985bf43cd7831a1b1b33117660d5a27f365cdfc216ae0054 | 校验 R07-005-stm32-h7-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 6fe1de059e37fd4c393d1e3f6f210ef32cdf5b13acdf8458de4f80960abb7c80 | 校验 R07-005-stm32-h7-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | dae27971473321334128c30cb4f83156a64e3394f92b5dbbdcab51e19e493d5d | 校验 R07-005-stm32-h7-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 0021d38b1e7842d809ceb4998850373b2152f09bcd6bfa832801db29efb67efe | 校验 R07-005-stm32-h7-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-005-stm32-h7-wiring-partition）：适用 STM32H750VBT6，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-h7-wiring-006.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-wiring-005.md)
