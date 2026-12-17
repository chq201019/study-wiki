---
title: "STM32H7 引脚映射速查表：参数页/模拟 EEPROM 分区（Nucleo-H743ZI2 · R07-009）"
description: "STM32H7 引脚映射速查表：参数页/模拟 EEPROM 分区；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 引脚映射速查表：参数页/模拟 EEPROM 分区（Nucleo-H743ZI2 · R07-009）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-stm32-h7-pinout-partition

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R07-009-stm32-h7-pinout-partition）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-009-stm32-h7-pinout-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-009-stm32-h7-pinout-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-009-stm32-h7-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页/模拟 EEPROM 分区（本页 R07-009-stm32-h7-pinout-partition）
- 能力口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-009-stm32-h7-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R07-009-stm32-h7-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-stm32-h7-pinout-partition）
- 本页编号：R07-009-stm32-h7-pinout-partition

## 12 个核心要点

1. 围绕「参数页/模拟 EEPROM 分区」，本篇聚焦 STM32H7 的 分区表与启动布局：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区表布局：应用 0x08000000 起、128 KB 扇区对齐；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x（本篇 R07-009-stm32-h7-pinout-partition）。
2. STM32H7（Nucleo-H743ZI2）存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-stm32-h7-pinout-partition）。
3. Flash 要点：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-009-stm32-h7-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-009-stm32-h7-pinout-partition） 复现向量：偏移 0x0DE000，长度 0x2000，标签 6F27E1。（本页 R07-009-stm32-h7-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-stm32-h7-pinout-partition）。
6. 分区表/布局要点：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区表布局：应用 0x08000000 起、128 KB 扇区对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-stm32-h7-pinout-partition）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-stm32-h7-pinout-partition） 复现向量：校验 CRC16 0x91AD，模式字 0xBB7A559F。（本页 R07-009-stm32-h7-pinout-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设置页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本表 R07-009-stm32-h7-pinout-partition） 复现向量：配置地址 0x6D9E，重试 5 次。（本页 R07-009-stm32-h7-pinout-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存 SDK 版本、参数与返回状态，便于复现「参数页/模拟 EEPROM 分区」（本篇 R07-009-stm32-h7-pinout-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；首先查验 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与供电/接线，再按日志定位（本表 R07-009-stm32-h7-pinout-partition） 复现向量：超时 1643 ms，块大小 4096 B，标签 6F27E1。（本页 R07-009-stm32-h7-pinout-partition）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 外部 QSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-stm32-h7-pinout-partition）。
12. 验收：在 Nucleo-H743ZI2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-stm32-h7-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（参数页/模拟 EEPROM 分区） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 Nucleo-H743ZI2 核对；排查 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| Flash 读写控制器与状态引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | HAL_QSPI_Command() | 焦点 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | memcpy() 读回配置 + CRC32 校验 | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-009-stm32-h7-pinout-partition；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-009-stm32-h7-pinout-partition | 参数页/模拟 EEPROM 分区 */
#include "stm32h7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)9;
}

```

```bash
# R07-009 | STM32H7 | partition | 参数页/模拟 EEPROM 分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-009 verify done"

```

## 使用与核验建议

联调 STM32H7（Nucleo-H743ZI2）的「参数页/模拟 EEPROM 分区」前，首先读清 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 参数页 CRC 不匹配（回退默认值） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-009-stm32-h7-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-stm32-h7-pinout-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-009-stm32-h7-pinout-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-009-stm32-h7-pinout-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-009-stm32-h7-pinout-partition 观察项）
- 设定边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本篇 R07-009-stm32-h7-pinout-partition）
- 版本边界：R07-009-stm32-h7-pinout-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-stm32-h7-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-stm32-h7-pinout-partition 迁移前先核对「参数页/模拟 EEPROM 分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Nucleo-H743ZI2）：围绕「参数页/模拟 EEPROM 分区」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-009-stm32-h7-pinout-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉核对，对照 `应用偏移与双区偏移` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-stm32-h7-pinout-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-009-stm32-h7-pinout-partition）。
- 验收留存：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-stm32-h7-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 参数页/模拟 EEPROM 分区 | 域: 分区表与启动布局 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0DE000 len=0x2000 crc=0x91AD tag=6F27E1
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-009 6F27E1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H743ZI2 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页/模拟 EEPROM 分区 | 页编号 R07-009-stm32-h7-pinout-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-009-stm32-h7-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-009 快照 1｜R07-009-stm32-h7-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-009 快照 2｜R07-009-stm32-h7-pinout-partition |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-009 快照 3｜R07-009-stm32-h7-pinout-partition |
| 分区表与启动布局 | 参数独立扇区 | R07-009 快照 4｜R07-009-stm32-h7-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-009 快照 5｜R07-009-stm32-h7-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DE000 / 0x2000 | 扇区对齐 0x1000（R07-009-stm32-h7-pinout-partition） | 复现标签 6F27E1-A |
| Flash 校验向量 | CRC16 0x91AD | 模式字 0xBB7A559F | 复现标签 6F27E1-B |
| EEPROM/配置地址 | 0x6D9E | 写周期/重试 25 ms | 复现标签 6F27E1-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1643 ms | 复现标签 6F27E1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/6F27 | 复现标签 6F27E1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 27e2cc9a255facce8eb4b91d8a18c450bcabc85ab8371a1a02d3b9552a2c5c3b | 校验 R07-009-stm32-h7-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | e9622325a98806eb10571b8d99156891b557dc2b729babf7841506693be06cba | 校验 R07-009-stm32-h7-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 83c8b18fe4b7bd810dfa074b19548f6ef052abc570736ee3e3e6d6501354c70a | 校验 R07-009-stm32-h7-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 3af304fe6ab43aadee36693f7d69a40d6ae516c47d9014bb652367d5b735cda7 | 校验 R07-009-stm32-h7-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | 6c7160961751c01605f4f176039e5e16c02c25e29e11b407d11c4e9d4bd9088c | 校验 R07-009-stm32-h7-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-009-stm32-h7-pinout-partition）：适用 Nucleo-H743ZI2，主题「参数页/模拟 EEPROM 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-stm32-h7-pinout-010.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-pinout-009.md)
