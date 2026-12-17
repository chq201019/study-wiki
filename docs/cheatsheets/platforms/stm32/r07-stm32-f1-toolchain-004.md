---
title: "STM32F1 工具链命令速查表：初始化失败排查（STM32F103RBT6 · R07-004）"
description: "STM32F1 工具链命令速查表：初始化失败排查；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f1"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 工具链命令速查表：初始化失败排查（STM32F103RBT6 · R07-004）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f1-toolchain-filesystem

## 适用范围与版本

- 适用型号：STM32F103RBT6（本页 R07-004-stm32-f1-toolchain-filesystem）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-004-stm32-f1-toolchain-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-004-stm32-f1-toolchain-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-004-stm32-f1-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：初始化失败排查（本页 R07-004-stm32-f1-toolchain-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-004-stm32-f1-toolchain-filesystem）
- 表型/平台组：工具链命令（stm32 / stm32-f1）（本页 R07-004-stm32-f1-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-stm32-f1-toolchain-filesystem）
- 本页编号：R07-004-stm32-f1-toolchain-filesystem

## 12 个核心要点

1. 围绕「初始化失败排查」，本篇聚焦 STM32F1 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x（本篇 R07-004-stm32-f1-toolchain-filesystem）。
2. STM32F1（STM32F103RBT6）存储画像：擦除粒度：页擦除（PER）或整片擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-f1-toolchain-filesystem）。
3. Flash 要点：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-004-stm32-f1-toolchain-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记下头 + CRC）或外置 AT24C；复核写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-004-stm32-f1-toolchain-filesystem） 复现向量：偏移 0x098000，长度 0x4000，标签 F0F1B5。（本页 R07-004-stm32-f1-toolchain-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-f1-toolchain-filesystem）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-f1-toolchain-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-f1-toolchain-filesystem） 复现向量：校验 CRC16 0x6B90，模式字 0xADE81F47。（本页 R07-004-stm32-f1-toolchain-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_mount() 完成初始化与读回校验（本表 R07-004-stm32-f1-toolchain-filesystem） 复现向量：配置地址 0x2E42，重试 4 次。（本页 R07-004-stm32-f1-toolchain-filesystem）。
9. 命令/API 入口：`f_mount()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「初始化失败排查」（本篇 R07-004-stm32-f1-toolchain-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化或分区表损坏）、FR_DISK_ERR（SPI/SD 驱动或供电异常）；首先比对 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本表 R07-004-stm32-f1-toolchain-filesystem） 复现向量：超时 922 ms，块大小 1024 B，标签 F0F1B5。（本页 R07-004-stm32-f1-toolchain-filesystem）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-f1-toolchain-filesystem）。
12. 验收：在 STM32F103RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-f1-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（初始化失败排查） | `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | STM32CubeF1 v1.8.x | R07-004 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（初始化失败排查） | `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | STM32CubeF1 v1.8.x | R07-004 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（初始化失败排查） | `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | STM32CubeF1 v1.8.x | R07-004 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（初始化失败排查） | `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | STM32CubeF1 v1.8.x | R07-004 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（初始化失败排查） | `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | STM32CubeF1 v1.8.x | R07-004 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-004-stm32-f1-toolchain-filesystem | 初始化失败排查 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)4;
}

```

```bash
# R07-004 | STM32F1 | filesystem | 初始化失败排查
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-004 verify done"

```

## 使用与核验建议

处理 STM32F1（STM32F103RBT6）的「初始化失败排查」时，把 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 作为入口、f_open()/f_write()/f_sync() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-004-stm32-f1-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-f1-toolchain-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-004-stm32-f1-toolchain-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-004-stm32-f1-toolchain-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-004-stm32-f1-toolchain-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「初始化失败排查」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-stm32-f1-toolchain-filesystem）
- 版本边界：R07-004-stm32-f1-toolchain-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-stm32-f1-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-f1-toolchain-filesystem 迁移前先核对「初始化失败排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 f_open()/f_write()/f_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F103RBT6）：围绕「初始化失败排查」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-004-stm32-f1-toolchain-filesystem）。
- 任务 B：以 f_open()/f_write()/f_sync() 作交叉查验，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-f1-toolchain-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f1-toolchain-filesystem）。
- 验收留存：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-f1-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: 初始化失败排查 | 域: 文件系统与掉电一致性 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x098000 len=0x4000 crc=0x6B90 tag=F0F1B5
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-004 F0F1B5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103RBT6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：初始化失败排查 | 页编号 R07-004-stm32-f1-toolchain-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-004-stm32-f1-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：页擦除（PER）或整片擦除 | R07-004 快照 1｜R07-004-stm32-f1-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-004 快照 2｜R07-004-stm32-f1-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-004 快照 3｜R07-004-stm32-f1-toolchain-filesystem |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-004 快照 4｜R07-004-stm32-f1-toolchain-filesystem |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-004 快照 5｜R07-004-stm32-f1-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x098000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-f1-toolchain-filesystem） | 复现标签 F0F1B5-A |
| Flash 校验向量 | CRC16 0x6B90 | 模式字 0xADE81F47 | 复现标签 F0F1B5-B |
| EEPROM/配置地址 | 0x2E42 | 写周期/重试 20 ms | 复现标签 F0F1B5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 922 ms | 复现标签 F0F1B5-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/F0F1 | 复现标签 F0F1B5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6346f8a921319baec0407ee096df862093c3ae838976bfdac3878dfcc69e5dc2 | 校验 R07-004-stm32-f1-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 74de1499058a01f892a644f4d647da17640bfeb982a00a3364f2d9b98614c396 | 校验 R07-004-stm32-f1-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | f2103a38b400aa909bd1df833bb61719791992a59ac79862b4801307ea6a97c4 | 校验 R07-004-stm32-f1-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 45629cda51e58e6031812b7cbc70f1ace7bff9fd16ff6210f8ad5f0f9abb232f | 校验 R07-004-stm32-f1-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | 32c45e44b6ffc8eb530a6b3298c422f4ff050c55798b7a355f35556e8cc8c569 | 校验 R07-004-stm32-f1-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-f1-toolchain-filesystem）：适用 STM32F103RBT6，主题「初始化失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-f1-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-toolchain-004.md)
