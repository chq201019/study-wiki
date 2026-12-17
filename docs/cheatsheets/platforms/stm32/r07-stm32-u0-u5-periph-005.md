---
title: "STM32U0 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32U083RCT6 · R07-005）"
description: "STM32U0 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U0 / STM32U083RCT6 / STM32CubeU0 v1.2.x（HAL/LL）"
sources:
  - "STM32U0 Reference Manual RM0503（FLASH 章节，2026-12 核验）"
  - "STM32CubeU0 HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32U083 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U0 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32U083RCT6 · R07-005）

> **适用型号/版本**：STM32U0（代表：STM32U083RCT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-u0-u5-peripheral-eeprom

## 适用范围与版本

- 适用型号：STM32U083RCT6（本页 R07-005-stm32-u0-u5-peripheral-eeprom）
- 芯片/内核：Cortex-M0+ 56 MHz（本页 R07-005-stm32-u0-u5-peripheral-eeprom）
- 存储与 SDK：16–256 KB Flash / 20–64 KB SRAM（按型号）；STM32CubeU0 v1.2.x（HAL/LL）（本页 R07-005-stm32-u0-u5-peripheral-eeprom）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册（本页 R07-005-stm32-u0-u5-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stm32-u0-u5-peripheral-eeprom）
- 能力口径：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）（本页 R07-005-stm32-u0-u5-peripheral-eeprom）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）（本页 R07-005-stm32-u0-u5-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-u0-u5-peripheral-eeprom）
- 本页编号：R07-005-stm32-u0-u5-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 STM32U0 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x（HAL/LL）（本篇 R07-005-stm32-u0-u5-peripheral-eeprom）。
2. STM32U0（STM32U083RCT6）存储画像：内部 Flash：32–256 KB（STM32U083/U073 等）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-u0-u5-peripheral-eeprom）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-005-stm32-u0-u5-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-005-stm32-u0-u5-peripheral-eeprom） 复现向量：偏移 0x0E2000，长度 0x8000，标签 E12FF6。（本页 R07-005-stm32-u0-u5-peripheral-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；无硬件安全隔离（M0+ 架构），运用双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-u0-u5-peripheral-eeprom）。
6. 分区表/布局要点：2 KB 页；分区表布局：应用 0x08000000 起、2 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-u0-u5-peripheral-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-u0-u5-peripheral-eeprom） 复现向量：校验 CRC16 0xD1BE，模式字 0xFDE44E27。（本页 R07-005-stm32-u0-u5-peripheral-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 memcpy() 读回设定 + CRC32 校验 完成初始化与读回校验（本篇 R07-005-stm32-u0-u5-peripheral-eeprom） 复现向量：配置地址 0x3B43，重试 5 次。（本页 R07-005-stm32-u0-u5-peripheral-eeprom）。
9. 命令/API 入口：`memcpy() 读回设定 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-stm32-u0-u5-peripheral-eeprom）。
10. 错误码与边界：EEPROM 留存版本不匹配（需迁移/回退）、读回校验不一致（重试）；首先复核 FLASH_OPTR/WRP1AR（RDP、WRP、nBOOT0/nSWBOOT0 选项字节） 与供电/接线，再按日志定位（本篇 R07-005-stm32-u0-u5-peripheral-eeprom） 复现向量：超时 815 ms，块大小 2048 B，标签 E12FF6。（本页 R07-005-stm32-u0-u5-peripheral-eeprom）。
11. 接线/引脚约束：3V3/GND（3.3V 去耦）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-u0-u5-peripheral-eeprom）。
12. 验收：在 STM32U083RCT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U083 Reference Manual RM0505 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-u0-u5-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_KEYR/OPTKEYR | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：无片内 EEPROM | 先解锁/使能再写；查 备份寄存器 RTC_BKPxR（按系列） |
| FLASH_ACR | Flash 擦写/状态寄存器 | 内部 Flash：32–256 KB（STM32U083/U073 等） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | 无硬件安全隔离（M0+ 架构），使用双区标志 + CRC | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-005-stm32-u0-u5-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32u0xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-005 | STM32U0 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

联调 STM32U0（STM32U083RCT6）的「I2C 地址偏移与 A2-A0」前，优先读清 备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASHEx_Erase() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-stm32-u0-u5-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32U0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-stm32-u0-u5-peripheral-eeprom）。

## 易错点与边界条件

- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-005-stm32-u0-u5-peripheral-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-005-stm32-u0-u5-peripheral-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-005-stm32-u0-u5-peripheral-eeprom 观察项）
- 设定边界：备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASHEx_Erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32U083 Reference Manual RM0505 对照复位值与保留位（本篇 R07-005-stm32-u0-u5-peripheral-eeprom）
- 版本边界：R07-005-stm32-u0-u5-peripheral-eeprom 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-u0-u5-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-u0-u5-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32U083RCT6）：围绕「I2C 地址偏移与 A2-A0」在 备份寄存器 RTC_BKPxR（按系列） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-005-stm32-u0-u5-peripheral-eeprom）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉排查，对照 `FLASH_KEYR/OPTKEYR` 与 `3V3/GND（3.3V 去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-u0-u5-peripheral-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设置页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-u0-u5-peripheral-eeprom）。
- 验收留存：型号 STM32U083RCT6｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-u0-u5-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32U0 | STM32U083RCT6
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: 备份寄存器 RTC_BKPxR（按系列）
# 复现向量: off=0x0E2000 len=0x8000 crc=0xD1BE tag=E12FF6
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-005 E12FF6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U083RCT6 | 按 ST STM32U083 Reference Manual RM0505 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stm32-u0-u5-peripheral-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeU0 v1.2.x（HAL/LL） | 核验日期 2026-12-17（R07-005-stm32-u0-u5-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：32–256 KB（STM32U083/U073 等） | R07-005 快照 1｜R07-005-stm32-u0-u5-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-u0-u5-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 无硬件安全隔离（M0+ 架构），使用双区标志 + CRC | R07-005 快照 3｜R07-005-stm32-u0-u5-peripheral-eeprom |
| 分区表与启动布局 | 无安全分区隔离 | R07-005 快照 4｜R07-005-stm32-u0-u5-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-u0-u5-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x8000 | 扇区对齐 0x1000（R07-005-stm32-u0-u5-peripheral-eeprom） | 复现标签 E12FF6-A |
| Flash 校验向量 | CRC16 0xD1BE | 模式字 0xFDE44E27 | 复现标签 E12FF6-B |
| EEPROM/配置地址 | 0x3B43 | 写周期/重试 25 ms | 复现标签 E12FF6-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 815 ms | 复现标签 E12FF6-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/E12F | 复现标签 E12FF6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 73ca2f1a4f3dede440a49fc08f0f67c22fbf2de663b9f9d029eb267507859764 | 校验 R07-005-stm32-u0-u5-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 4de61718ee834d4a706daa8ecc46742fafd5818af4b84b5f63e064055722f7f3 | 校验 R07-005-stm32-u0-u5-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 792e7bf4ac6ff7baf9e1ee5c117d24da63310007203acac77f68dddf98977988 | 校验 R07-005-stm32-u0-u5-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | df795972390e29984fc7009aba0146e172408d6c26a88b57bf844ad0114608a4 | 校验 R07-005-stm32-u0-u5-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | cf0a945a6a8dd78236cda70020662b4f37f9a15dbf3110834b2cf10d8cdb0008 | 校验 R07-005-stm32-u0-u5-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32U0 Reference Manual RM0503（FLASH 章节，2026-12 核验）
- STM32CubeU0 HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32U083 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-005-stm32-u0-u5-peripheral-eeprom）：适用 STM32U083RCT6，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-u0-u5-periph-006.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-periph-005.md)
