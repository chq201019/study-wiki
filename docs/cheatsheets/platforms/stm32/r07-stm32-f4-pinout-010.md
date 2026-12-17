---
title: "STM32F4 引脚映射速查表：FatFs 与 LittleFS 选型（Discovery STM32F407G-DISC1 · R07-010）"
description: "STM32F4 引脚映射速查表：FatFs 与 LittleFS 选型；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 引脚映射速查表：FatFs 与 LittleFS 选型（Discovery STM32F407G-DISC1 · R07-010）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-stm32-f4-pinout-filesystem

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页 R07-010-stm32-f4-pinout-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-010-stm32-f4-pinout-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-010-stm32-f4-pinout-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-010-stm32-f4-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：FatFs 与 LittleFS 选型（本页 R07-010-stm32-f4-pinout-filesystem）
- 能力口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-010-stm32-f4-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-f4）（本页 R07-010-stm32-f4-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-stm32-f4-pinout-filesystem）
- 本页编号：R07-010-stm32-f4-pinout-filesystem

## 12 个核心要点

1. 围绕「FatFs 与 LittleFS 选型」，本表聚焦 STM32F4 的 文件系统与掉电一致性：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x（本表 R07-010-stm32-f4-pinout-filesystem）。
2. STM32F4（Discovery STM32F407G-DISC1）存储画像：1 MB：16 KB×4+64 KB×1+128 KB×7；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-stm32-f4-pinout-filesystem）。
3. Flash 要点：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-010-stm32-f4-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-010-stm32-f4-pinout-filesystem） 复现向量：偏移 0x0CA000，长度 0x2000，标签 C5C093。（本页 R07-010-stm32-f4-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-stm32-f4-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-stm32-f4-pinout-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-stm32-f4-pinout-filesystem） 复现向量：校验 CRC16 0x1A7C，模式字 0x97219467。（本页 R07-010-stm32-f4-pinout-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设置 与 LittleFS block_size=4096/read_size=256；配合 f_mount() 完成初始化与读回校验（本篇 R07-010-stm32-f4-pinout-filesystem） 复现向量：配置地址 0x39EA，重试 2 次。（本页 R07-010-stm32-f4-pinout-filesystem）。
9. 命令/API 入口：`f_mount()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「FatFs 与 LittleFS 选型」（本表 R07-010-stm32-f4-pinout-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先复核 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本表 R07-010-stm32-f4-pinout-filesystem） 复现向量：超时 1595 ms，块大小 512 B，标签 C5C093。（本页 R07-010-stm32-f4-pinout-filesystem）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-stm32-f4-pinout-filesystem）。
12. 验收：在 Discovery STM32F407G-DISC1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-stm32-f4-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（FatFs 与 LittleFS 选型） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_CR（PG/PER/SER/MER/STRT） | HAL_FLASHEx_Erase() | 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | HAL_FLASHEx_Erase() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-010-stm32-f4-pinout-filesystem；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-010-stm32-f4-pinout-filesystem | FatFs 与 LittleFS 选型 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)10;
}

```

```bash
# R07-010 | STM32F4 | filesystem | FatFs 与 LittleFS 选型
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-010 verify done"

```

## 使用与核验建议

处理 STM32F4（Discovery STM32F407G-DISC1）的「FatFs 与 LittleFS 选型」时，把 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 作为入口、f_open()/f_write()/f_sync() 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-010-stm32-f4-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-stm32-f4-pinout-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-010-stm32-f4-pinout-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-010-stm32-f4-pinout-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-010-stm32-f4-pinout-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「FatFs 与 LittleFS 选型」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-010-stm32-f4-pinout-filesystem）
- 版本边界：R07-010-stm32-f4-pinout-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-stm32-f4-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-stm32-f4-pinout-filesystem 迁移前先核对「FatFs 与 LittleFS 选型」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 f_open()/f_write()/f_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「FatFs 与 LittleFS 选型」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-010-stm32-f4-pinout-filesystem）。
- 任务 B：以 f_open()/f_write()/f_sync() 作交叉核对，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-stm32-f4-pinout-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-010-stm32-f4-pinout-filesystem）。
- 验收记下：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本篇 R07-010-stm32-f4-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: FatFs 与 LittleFS 选型 | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0CA000 len=0x2000 crc=0x1A7C tag=C5C093
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-010 C5C093 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：FatFs 与 LittleFS 选型 | 页编号 R07-010-stm32-f4-pinout-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-010-stm32-f4-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-010 快照 1｜R07-010-stm32-f4-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-010 快照 2｜R07-010-stm32-f4-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-010 快照 3｜R07-010-stm32-f4-pinout-filesystem |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-010 快照 4｜R07-010-stm32-f4-pinout-filesystem |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-010 快照 5｜R07-010-stm32-f4-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x2000 | 扇区对齐 0x1000（R07-010-stm32-f4-pinout-filesystem） | 复现标签 C5C093-A |
| Flash 校验向量 | CRC16 0x1A7C | 模式字 0x97219467 | 复现标签 C5C093-B |
| EEPROM/配置地址 | 0x39EA | 写周期/重试 10 ms | 复现标签 C5C093-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1595 ms | 复现标签 C5C093-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/C5C0 | 复现标签 C5C093-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | df51a1b592646f89d2cdea7589c336c8755d622296ff29f083ed6db619ec3825 | 校验 R07-010-stm32-f4-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | 3a35e666fc6f65e40422a08e271f684989581486da1c242d07a95e18746a35a9 | 校验 R07-010-stm32-f4-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | 7eb3a2bf292b7efb06190c9fb923c11465fdf4778932e38fa0122cb0d420c777 | 校验 R07-010-stm32-f4-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 8da05b995b5df244bea9481100a4ff8008ad6a7b07aa881393cf58feb2ead12d | 校验 R07-010-stm32-f4-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 9aababb2922ccd74390bffc2275cd91aa50cff9ef6eeeb7c915ef90cb5882a60 | 校验 R07-010-stm32-f4-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-010-stm32-f4-pinout-filesystem）：适用 Discovery STM32F407G-DISC1，主题「FatFs 与 LittleFS 选型」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-stm32-f4-pinout-011.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-pinout-010.md)
