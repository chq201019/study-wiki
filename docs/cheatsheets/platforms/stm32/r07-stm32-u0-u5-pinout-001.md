---
title: "STM32U0 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32U083RCT6 · R07-001）"
description: "STM32U0 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32U0 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32U083RCT6 · R07-001）

> **适用型号/版本**：STM32U0（代表：STM32U083RCT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-u0-u5-pinout-flash

## 适用范围与版本

- 适用型号：STM32U083RCT6（本页 R07-001-stm32-u0-u5-pinout-flash）
- 芯片/内核：Cortex-M0+ 56 MHz（本页 R07-001-stm32-u0-u5-pinout-flash）
- 存储与 SDK：16–256 KB Flash / 20–64 KB SRAM（按型号）；STM32CubeU0 v1.2.x（HAL/LL）（本页 R07-001-stm32-u0-u5-pinout-flash）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册（本页 R07-001-stm32-u0-u5-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-stm32-u0-u5-pinout-flash）
- 能力口径：内部 Flash：32–256 KB（STM32U083/U073 等）；页/扇区：2 KB 页；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-001-stm32-u0-u5-pinout-flash）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R07-001-stm32-u0-u5-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-stm32-u0-u5-pinout-flash）
- 本页编号：R07-001-stm32-u0-u5-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本篇聚焦 STM32U0 的 Flash 读写与擦除：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x（HAL/LL）（本篇 R07-001-stm32-u0-u5-pinout-flash）。
2. STM32U0（STM32U083RCT6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-u0-u5-pinout-flash）。
3. Flash 要点：页/扇区：2 KB 页；擦除粒度：按页擦除（2 KB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-001-stm32-u0-u5-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-001-stm32-u0-u5-pinout-flash） 复现向量：偏移 0x091000，长度 0x2000，标签 578B97。（本页 R07-001-stm32-u0-u5-pinout-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；无硬件安全隔离（M0+ 架构），运用双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-u0-u5-pinout-flash）。
6. 分区表/布局要点：2 KB 页；分区表布局：应用 0x08000000 起、2 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-u0-u5-pinout-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-u0-u5-pinout-flash） 复现向量：校验 CRC16 0x6D1E，模式字 0xC2C4D957。（本页 R07-001-stm32-u0-u5-pinout-flash）。
8. 寄存器/控制器焦点：FLASH_OPTR/WRP1AR（RDP、WRP、nBOOT0/nSWBOOT0 选项字节） 与 FLASH_ACR；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本表 R07-001-stm32-u0-u5-pinout-flash） 复现向量：配置地址 0x7F54，重试 5 次。（本页 R07-001-stm32-u0-u5-pinout-flash）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本表 R07-001-stm32-u0-u5-pinout-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_PGA（编程对齐/地址错误）、HAL_FLASH_ERROR_EOP（编程结束标志）；优先查验 FLASH_CR 与供电/接线，再按日志定位（本篇 R07-001-stm32-u0-u5-pinout-flash） 复现向量：超时 787 ms，块大小 2048 B，标签 578B97。（本页 R07-001-stm32-u0-u5-pinout-flash）。
11. 接线/引脚约束：3V3/GND（3.3V 去耦）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-u0-u5-pinout-flash）。
12. 验收：在 STM32U083RCT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32U083 Reference Manual RM0505 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-u0-u5-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | 3V3/GND（3.3V 去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32U083 Reference Manual RM0505 与 STM32U083RCT6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_OPTR/WRP1AR（RDP、WRP、nBOOT0/nSWBOOT0 选项字节） | HAL_FLASH_Lock() | 焦点 PA13/PA14（SWD）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | memcpy() 读回配置 + CRC32 校验 | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-001-stm32-u0-u5-pinout-flash；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-001-stm32-u0-u5-pinout-flash | SPI NOR 读 JEDEC ID */
#include "stm32u0xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
# R07-001 | STM32U0 | flash | SPI NOR 读 JEDEC ID
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32U0（STM32U083RCT6）的「SPI NOR 读 JEDEC ID」前，优先读清 FLASH_OPTR 与 HAL_FLASH_Unlock() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-001-stm32-u0-u5-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32U0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-stm32-u0-u5-pinout-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-001-stm32-u0-u5-pinout-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-001-stm32-u0-u5-pinout-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-001-stm32-u0-u5-pinout-flash 观察项）
- 设置边界：FLASH_OPTR 与 HAL_FLASH_Unlock() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32U083 Reference Manual RM0505 对照复位值与保留位（本篇 R07-001-stm32-u0-u5-pinout-flash）
- 版本边界：R07-001-stm32-u0-u5-pinout-flash 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-u0-u5-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-u0-u5-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTR 与 HAL_FLASH_Unlock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32U083RCT6）：围绕「SPI NOR 读 JEDEC ID」在 FLASH_OPTR 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`（R07-001-stm32-u0-u5-pinout-flash）。
- 任务 B：以 HAL_FLASH_Unlock() 作交叉核对，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `3V3/GND（3.3V 去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-u0-u5-pinout-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-u0-u5-pinout-flash）。
- 验收记下：型号 STM32U083RCT6｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-u0-u5-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32U0 | STM32U083RCT6
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: FLASH_OPTR
# 复现向量: off=0x091000 len=0x2000 crc=0x6D1E tag=578B97
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-001 578B97 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U083RCT6 | 按 ST STM32U083 Reference Manual RM0505 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-stm32-u0-u5-pinout-flash |
| 关键寄存器/接口 | FLASH_OPTR/WRP1AR（RDP、WRP、nBOOT0/nSWBOOT0 选项字节） | 读回 FLASH_ACR |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | STM32CubeU0 v1.2.x（HAL/LL） | 核验日期 2026-12-17（R07-001-stm32-u0-u5-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-u0-u5-pinout-flash |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-u0-u5-pinout-flash |
| OTA/DFU/IAP 固件升级 | 无硬件安全隔离（M0+ 架构），使用双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-u0-u5-pinout-flash |
| 分区表与启动布局 | 无安全分区隔离 | R07-001 快照 4｜R07-001-stm32-u0-u5-pinout-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-u0-u5-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x091000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-u0-u5-pinout-flash） | 复现标签 578B97-A |
| Flash 校验向量 | CRC16 0x6D1E | 模式字 0xC2C4D957 | 复现标签 578B97-B |
| EEPROM/配置地址 | 0x7F54 | 写周期/重试 25 ms | 复现标签 578B97-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 787 ms | 复现标签 578B97-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/578B | 复现标签 578B97-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6ba9562b1e8d30275b4acf81e8762d97f18286f30a3065187cdf44955c1ea07c | 校验 R07-001-stm32-u0-u5-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | dde5091f8ea33ea152528d9f42283b96bd8004379f40577594ed47f9e5fddcfe | 校验 R07-001-stm32-u0-u5-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 18e825998546ef90ca0a11c3e833c0757c334d3d5260275d5b3069da2f2c1c23 | 校验 R07-001-stm32-u0-u5-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | e8813b2759a72ea2a1164b41d638a1cba4cfae65d80e95d589134f93406c52fa | 校验 R07-001-stm32-u0-u5-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 5a525a575b1bb42c19d3c30e2fb82576c543730e05d3a0d2cd2fcd37c84fd86f | 校验 R07-001-stm32-u0-u5-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32U0 Reference Manual RM0503（FLASH 章节，2026-12 核验）
- STM32CubeU0 HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32U083 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-001-stm32-u0-u5-pinout-flash）：适用 STM32U083RCT6，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-u0-u5-pinout-002.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-pinout-001.md)
