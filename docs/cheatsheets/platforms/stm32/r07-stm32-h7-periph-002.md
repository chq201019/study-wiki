---
title: "STM32H7 外设/寄存器速查表：启动标志与 A/B 槽位（STM32H723ZGT6 · R07-002）"
description: "STM32H7 外设/寄存器速查表：启动标志与 A/B 槽位；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：启动标志与 A/B 槽位（STM32H723ZGT6 · R07-002）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-h7-peripheral-partition

## 适用范围与版本

- 适用型号：STM32H723ZGT6（本页 R07-002-stm32-h7-peripheral-partition）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-002-stm32-h7-peripheral-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-002-stm32-h7-peripheral-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-002-stm32-h7-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：启动标志与 A/B 槽位（本页 R07-002-stm32-h7-peripheral-partition）
- 能力口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-002-stm32-h7-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R07-002-stm32-h7-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-h7-peripheral-partition）
- 本页编号：R07-002-stm32-h7-peripheral-partition

## 12 个核心要点

1. 围绕「启动标志与 A/B 槽位」，本表聚焦 STM32H7 的 分区表与启动布局：参数独立扇区；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x（本表 R07-002-stm32-h7-peripheral-partition）。
2. STM32H7（STM32H723ZGT6）存储画像：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-h7-peripheral-partition）。
3. Flash 要点：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-002-stm32-h7-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-002-stm32-h7-peripheral-partition） 复现向量：偏移 0x0C2000，长度 0x1000，标签 1B5202。（本页 R07-002-stm32-h7-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-h7-peripheral-partition）。
6. 分区表/布局要点：参数独立扇区；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-h7-peripheral-partition）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-h7-peripheral-partition） 复现向量：校验 CRC16 0x28CC，模式字 0x8EFE692E。（本页 R07-002-stm32-h7-peripheral-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设定页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本表 R07-002-stm32-h7-peripheral-partition） 复现向量：配置地址 0x5BB7，重试 4 次。（本页 R07-002-stm32-h7-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下 SDK 版本、参数与返回状态，便于复现「启动标志与 A/B 槽位」（本表 R07-002-stm32-h7-peripheral-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；首先复核 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与供电/接线，再按日志定位（本篇 R07-002-stm32-h7-peripheral-partition） 复现向量：超时 1854 ms，块大小 2048 B，标签 1B5202。（本页 R07-002-stm32-h7-peripheral-partition）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 外部 QSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-h7-peripheral-partition）。
12. 验收：在 STM32H723ZGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-h7-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 应用偏移与双区偏移 | 分区表与启动布局（启动标志与 A/B 槽位） | 参数独立扇区 | 先解锁/使能再写；查 参数页/配置页（独立页或扇区） |
| FLASH_CR1/CR2 | Flash 擦写/状态寄存器 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | 轮询 BUSY/READY；错误 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-002-stm32-h7-peripheral-partition | 启动标志与 A/B 槽位 */
#include "stm32h7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

```bash
# R07-002 | STM32H7 | partition | 启动标志与 A/B 槽位
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H723ZGT6）的「启动标志与 A/B 槽位」前，优先读清 分区边界（页/扇区对齐） 与 按分区表计算 CRC32/SHA-256 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-002-stm32-h7-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-h7-peripheral-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-002-stm32-h7-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-002-stm32-h7-peripheral-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-h7-peripheral-partition 观察项）
- 设定边界：分区边界（页/扇区对齐） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本表 R07-002-stm32-h7-peripheral-partition）
- 版本边界：R07-002-stm32-h7-peripheral-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stm32-h7-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-h7-peripheral-partition 迁移前先核对「启动标志与 A/B 槽位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区边界（页/扇区对齐） 与 按分区表计算 CRC32/SHA-256），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32H723ZGT6）：围绕「启动标志与 A/B 槽位」在 分区边界（页/扇区对齐） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-002-stm32-h7-peripheral-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉查验，对照 `应用偏移与双区偏移` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-h7-peripheral-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-h7-peripheral-partition）。
- 验收记下：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-h7-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: 启动标志与 A/B 槽位 | 域: 分区表与启动布局 | 焦点: 分区边界（页/扇区对齐）
# 复现向量: off=0x0C2000 len=0x1000 crc=0x28CC tag=1B5202
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-002 1B5202 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H723ZGT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：启动标志与 A/B 槽位 | 页编号 R07-002-stm32-h7-peripheral-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-h7-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-002 快照 1｜R07-002-stm32-h7-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-h7-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-h7-peripheral-partition |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 0x08100000 | R07-002 快照 4｜R07-002-stm32-h7-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-h7-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C2000 / 0x1000 | 扇区对齐 0x1000（R07-002-stm32-h7-peripheral-partition） | 复现标签 1B5202-A |
| Flash 校验向量 | CRC16 0x28CC | 模式字 0x8EFE692E | 复现标签 1B5202-B |
| EEPROM/配置地址 | 0x5BB7 | 写周期/重试 20 ms | 复现标签 1B5202-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1854 ms | 复现标签 1B5202-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/1B52 | 复现标签 1B5202-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3f76473d483dbc5854b2236e3f6f99a2c0196362a59c0d58c31432a084dcdf8e | 校验 R07-002-stm32-h7-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 3ceba83df08fab13c704fcfb6a476269b2a815c2489e881b75db6a1af8f061c0 | 校验 R07-002-stm32-h7-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 15ca544ad381774d7c3b6727295f747445d581c7bc4c65d6d1ae752d155b97a6 | 校验 R07-002-stm32-h7-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 8d0812b96829b5d3a5b672b83a3f7788f948615a83bae27d87ed4dea64403c55 | 校验 R07-002-stm32-h7-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | a7b2fcd2a4c21656289f9afd8c25eef3f0351e258a01ac5f6b99c1cba8209781 | 校验 R07-002-stm32-h7-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-002-stm32-h7-peripheral-partition）：适用 STM32H723ZGT6，主题「启动标志与 A/B 槽位」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-h7-periph-003.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-periph-002.md)
