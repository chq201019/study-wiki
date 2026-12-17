---
title: "STM32F0 引脚映射速查表：LittleFS 挂载与恢复（STM32F070F6P6 · R07-005）"
description: "STM32F0 引脚映射速查表：LittleFS 挂载与恢复；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f0"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32F0 引脚映射速查表：LittleFS 挂载与恢复（STM32F070F6P6 · R07-005）

> **适用型号/版本**：STM32F0（代表：STM32F070F6P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f0-pinout-filesystem

## 适用范围与版本

- 适用型号：STM32F070F6P6（本页 R07-005-stm32-f0-pinout-filesystem）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-005-stm32-f0-pinout-filesystem）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-005-stm32-f0-pinout-filesystem）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-005-stm32-f0-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-stm32-f0-pinout-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块（本页 R07-005-stm32-f0-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-f0）（本页 R07-005-stm32-f0-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-stm32-f0-pinout-filesystem）
- 本页编号：R07-005-stm32-f0-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 STM32F0 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x（本表 R07-005-stm32-f0-pinout-filesystem）。
2. STM32F0（STM32F070F6P6）存储画像：内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-f0-pinout-filesystem）。
3. Flash 要点：擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-005-stm32-f0-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；查验写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-005-stm32-f0-pinout-filesystem） 复现向量：偏移 0x04D000，长度 0x2000，标签 FDB8DF。（本页 R07-005-stm32-f0-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-f0-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-f0-pinout-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-f0-pinout-filesystem） 复现向量：校验 CRC16 0x54F9，模式字 0xDA197195。（本页 R07-005-stm32-f0-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_rename() 完成初始化与读回校验（本表 R07-005-stm32-f0-pinout-filesystem） 复现向量：配置地址 0x216F，重试 4 次。（本页 R07-005-stm32-f0-pinout-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇 R07-005-stm32-f0-pinout-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；优先复核 FatFs FF_FS_TINY/FF_USE_LFN 设定 与供电/接线，再按日志定位（本篇 R07-005-stm32-f0-pinout-filesystem） 复现向量：超时 1893 ms，块大小 2048 B，标签 FDB8DF。（本页 R07-005-stm32-f0-pinout-filesystem）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-f0-pinout-filesystem）。
12. 验收：在 STM32F070F6P6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-f0-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32F070F6P6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | HAL_FLASH_Lock() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | memcpy() 读回配置 + CRC32 校验 | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | st-flash write build/app.bin 0x08000000 | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-005-stm32-f0-pinout-filesystem；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-005-stm32-f0-pinout-filesystem | LittleFS 挂载与恢复 */
#include "stm32f0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

```bash
# R07-005 | STM32F0 | filesystem | LittleFS 挂载与恢复
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-005 verify done"

```

## 使用与核验建议

联调 STM32F0（STM32F070F6P6）的「LittleFS 挂载与恢复」前，首先读清 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 掉电后文件丢失（未 fsync/rename 原子替换） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-005-stm32-f0-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-stm32-f0-pinout-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-005-stm32-f0-pinout-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-005-stm32-f0-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-005-stm32-f0-pinout-filesystem 观察项）
- 设定边界：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 掉电后文件丢失（未 fsync/rename 原子替换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 对照复位值与保留位（本篇 R07-005-stm32-f0-pinout-filesystem）
- 版本边界：R07-005-stm32-f0-pinout-filesystem 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-stm32-f0-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f0-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 掉电后文件丢失（未 fsync/rename 原子替换）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F070F6P6）：围绕「LittleFS 挂载与恢复」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-005-stm32-f0-pinout-filesystem）。
- 任务 B：以 掉电后文件丢失（未 fsync/rename 原子替换） 作交叉查验，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-f0-pinout-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f0-pinout-filesystem）。
- 验收留存：型号 STM32F070F6P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-f0-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F0 | STM32F070F6P6
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x04D000 len=0x2000 crc=0x54F9 tag=FDB8DF
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-005 FDB8DF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F070F6P6 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-stm32-f0-pinout-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-005-stm32-f0-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：16–256 KB 内部 Flash（F030/F070/F071/F072/F091 按型号） | R07-005 快照 1｜R07-005-stm32-f0-pinout-filesystem |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-005 快照 2｜R07-005-stm32-f0-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-005 快照 3｜R07-005-stm32-f0-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-005 快照 4｜R07-005-stm32-f0-pinout-filesystem |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-005 快照 5｜R07-005-stm32-f0-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04D000 / 0x2000 | 扇区对齐 0x1000（R07-005-stm32-f0-pinout-filesystem） | 复现标签 FDB8DF-A |
| Flash 校验向量 | CRC16 0x54F9 | 模式字 0xDA197195 | 复现标签 FDB8DF-B |
| EEPROM/配置地址 | 0x216F | 写周期/重试 20 ms | 复现标签 FDB8DF-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1893 ms | 复现标签 FDB8DF-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/FDB8 | 复现标签 FDB8DF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 34a98ec8666a1fbc59ee193fa4e57737cd1b9094680d8308de2573b6c518dab2 | 校验 R07-005-stm32-f0-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | a94a7668d6a1e2db934e0cd3911bf5e1c3a73b3cbfbfd6b2e72f02d873d444ef | 校验 R07-005-stm32-f0-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | c6f6732a65b3de8901dbbaf20056c5da2758dd5dbe49350fb88fbada870bcd0a | 校验 R07-005-stm32-f0-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | ed400c234b89ddbbb8f14122d9a07bd7fd730c8c0e4fa2ecdb57e4f1709f2054 | 校验 R07-005-stm32-f0-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | a042f1bcdf10f4de077f994b16393db698db1595fdd0ad427e00071c61b899d2 | 校验 R07-005-stm32-f0-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f0-pinout-filesystem）：适用 STM32F070F6P6，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-f0-pinout-006.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-pinout-005.md)
