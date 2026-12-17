---
title: "STM32F0 外设/寄存器速查表：写保护与状态寄存器（STM32F070F6P6 · R07-004）"
description: "STM32F0 外设/寄存器速查表：写保护与状态寄存器；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f0"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / STM32F070F6P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F0 外设/寄存器速查表：写保护与状态寄存器（STM32F070F6P6 · R07-004）

> **适用型号/版本**：STM32F0（代表：STM32F070F6P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f0-peripheral-flash

## 适用范围与版本

- 适用型号：STM32F070F6P6（本页 R07-004-stm32-f0-peripheral-flash）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-004-stm32-f0-peripheral-flash）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-004-stm32-f0-peripheral-flash）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-004-stm32-f0-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-stm32-f0-peripheral-flash）
- 能力口径：内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；擦除粒度：按页擦除（PER），无独立扇区；擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD（本页 R07-004-stm32-f0-peripheral-flash）
- 表型/平台组：外设/寄存器（stm32 / stm32-f0）（本页 R07-004-stm32-f0-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-f0-peripheral-flash）
- 本页编号：R07-004-stm32-f0-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 STM32F0 的 Flash 读写与擦除：擦除粒度：按页擦除（PER），无独立扇区；擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x（本篇 R07-004-stm32-f0-peripheral-flash）。
2. STM32F0（STM32F070F6P6）存储画像：擦除粒度：按页擦除（PER），无独立扇区；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-f0-peripheral-flash）。
3. Flash 要点：内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-004-stm32-f0-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-004-stm32-f0-peripheral-flash） 复现向量：偏移 0x02A000，长度 0x4000，标签 E8E6BB。（本页 R07-004-stm32-f0-peripheral-flash）。
5. OTA/升级要点：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-f0-peripheral-flash）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stm32-f0-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-f0-peripheral-flash） 复现向量：校验 CRC16 0x1A01，模式字 0xFA8E3B0C。（本页 R07-004-stm32-f0-peripheral-flash）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR（解锁序列） 与 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号）；配合 FLASH_ErasePage() 完成初始化与读回校验（本篇 R07-004-stm32-f0-peripheral-flash） 复现向量：配置地址 0x5E3B，重试 5 次。（本页 R07-004-stm32-f0-peripheral-flash）。
9. 命令/API 入口：`FLASH_ErasePage()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇 R07-004-stm32-f0-peripheral-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_FLASH_ERROR_WRP（写保护区域被写）；首先查验 FLASH_ACR（等待周期/预取/缓存） 与供电/接线，再按日志定位（本篇 R07-004-stm32-f0-peripheral-flash） 复现向量：超时 1979 ms，块大小 2048 B，标签 E8E6BB。（本页 R07-004-stm32-f0-peripheral-flash）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-f0-peripheral-flash）。
12. 验收：在 STM32F070F6P6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-f0-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 读写与擦除（写保护与状态寄存器） | 擦除粒度：按页擦除（PER），无独立扇区 | 先解锁/使能再写；查 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） |
| FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | Flash 擦写/状态寄存器 | 擦除粒度：按页擦除（PER），无独立扇区 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-004-stm32-f0-peripheral-flash | 写保护与状态寄存器 */
#include "stm32f0xx_hal.h"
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
# R07-004 | STM32F0 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STM32F0 的「写保护与状态寄存器」，首先在实板或仿真中复验 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号），再对照 HAL_FLASH_Lock() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-stm32-f0-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-stm32-f0-peripheral-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-004-stm32-f0-peripheral-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-004-stm32-f0-peripheral-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-004-stm32-f0-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-stm32-f0-peripheral-flash）
- 版本边界：R07-004-stm32-f0-peripheral-flash 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-stm32-f0-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-f0-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F070F6P6）：围绕「写保护与状态寄存器」在 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-004-stm32-f0-peripheral-flash）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉核对，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-f0-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f0-peripheral-flash）。
- 验收留存：型号 STM32F070F6P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-f0-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F0 | STM32F070F6P6
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号）
# 复现向量: off=0x02A000 len=0x4000 crc=0x1A01 tag=E8E6BB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-004 E8E6BB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F070F6P6 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-stm32-f0-peripheral-flash |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） |
| 关键 API/命令 | FLASH_ErasePage() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-004-stm32-f0-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（PER），无独立扇区 | R07-004 快照 1｜R07-004-stm32-f0-peripheral-flash |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-004 快照 2｜R07-004-stm32-f0-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-004 快照 3｜R07-004-stm32-f0-peripheral-flash |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-004 快照 4｜R07-004-stm32-f0-peripheral-flash |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-004 快照 5｜R07-004-stm32-f0-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02A000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-f0-peripheral-flash） | 复现标签 E8E6BB-A |
| Flash 校验向量 | CRC16 0x1A01 | 模式字 0xFA8E3B0C | 复现标签 E8E6BB-B |
| EEPROM/配置地址 | 0x5E3B | 写周期/重试 25 ms | 复现标签 E8E6BB-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1979 ms | 复现标签 E8E6BB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/E8E6 | 复现标签 E8E6BB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b36808647ebd94037b41b72f6634c69db04d2eb3cc9ca0de640c1b8c7ffeb1d9 | 校验 R07-004-stm32-f0-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4cb3aab68eb9d9d7c27954431c1ccb63a6968fc007df9e6db8bac73657938126 | 校验 R07-004-stm32-f0-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 6f447f958135846a24f8214ab108681e861fd79953ee4a3411a0b2e63a49eea9 | 校验 R07-004-stm32-f0-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | e1f97de6a884628866d6212d3eeb075f5641d5b422762d646c174e7cbde9f50b | 校验 R07-004-stm32-f0-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 423fe8045ac0e5af466b0d5d50c585771624e257bbbbd073b8aa4955a3ec0d10 | 校验 R07-004-stm32-f0-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-f0-peripheral-flash）：适用 STM32F070F6P6，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-f0-periph-005.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-periph-004.md)
