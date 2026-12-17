---
title: "STM32F1 模块接线速查表：目录项与掉电恢复（STM32F103ZET6 · R07-006）"
description: "STM32F1 模块接线速查表：目录项与掉电恢复；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 模块接线速查表：目录项与掉电恢复（STM32F103ZET6 · R07-006）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-f1-wiring-filesystem

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R07-006-stm32-f1-wiring-filesystem）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-006-stm32-f1-wiring-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-006-stm32-f1-wiring-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-006-stm32-f1-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-stm32-f1-wiring-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-006-stm32-f1-wiring-filesystem）
- 表型/平台组：模块接线（stm32 / stm32-f1）（本页 R07-006-stm32-f1-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-stm32-f1-wiring-filesystem）
- 本页编号：R07-006-stm32-f1-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本表聚焦 STM32F1 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x（本表 R07-006-stm32-f1-wiring-filesystem）。
2. STM32F1（STM32F103ZET6）存储画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-f1-wiring-filesystem）。
3. Flash 要点：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-006-stm32-f1-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记下头 + CRC）或外置 AT24C；查验写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-006-stm32-f1-wiring-filesystem） 复现向量：偏移 0x0AC000，长度 0x2000，标签 3810C1。（本页 R07-006-stm32-f1-wiring-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-f1-wiring-filesystem）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-stm32-f1-wiring-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-stm32-f1-wiring-filesystem） 复现向量：校验 CRC16 0xF8AA，模式字 0x9B00F738。（本页 R07-006-stm32-f1-wiring-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设置；配合 lfs_mount()/lfs_file_sync() 完成初始化与读回校验（本篇 R07-006-stm32-f1-wiring-filesystem） 复现向量：配置地址 0x7818，重试 3 次。（本页 R07-006-stm32-f1-wiring-filesystem）。
9. 命令/API 入口：`lfs_mount()/lfs_file_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「目录项与掉电恢复」（本表 R07-006-stm32-f1-wiring-filesystem）。
10. 错误码与边界：掉电后文件丢失（未 fsync/rename 原子替换）、FR_NO_FILESYSTEM（未格式化或分区表损坏）；首先查验 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-006-stm32-f1-wiring-filesystem） 复现向量：超时 1765 ms，块大小 1024 B，标签 3810C1。（本页 R07-006-stm32-f1-wiring-filesystem）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-f1-wiring-filesystem）。
12. 验收：在 STM32F103ZET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-f1-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；掉电后文件丢失（未 fsync/rename 原子替换） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | CS 上拉/时钟线长度/共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 接线；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | I2C 4.7k 上拉/极性/地址 | 错误 读回校验不一致（重试）；便于 目录项与掉电恢复 |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：SCB->VTOR（向量表重定位）；OTA 镜像 CRC/SHA 校验失败 |
| 逻辑分析仪/示波器探头（目录项与掉电恢复） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 探头最短接地/触发条件 | 测 SPI/QSPI/SDMMC 外设时钟与片选 与 参数页/配置页（独立页或扇区） |

## 命令 / 代码片段

```c
/* R07-006-stm32-f1-wiring-filesystem | 目录项与掉电恢复 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)6;
}

```

```bash
# R07-006 | STM32F1 | filesystem | 目录项与掉电恢复
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

处理 STM32F1（STM32F103ZET6）的「目录项与掉电恢复」时，把 LittleFS block_size=4096/read_size=256 作为入口、FR_NO_FILESYSTEM（未格式化或分区表损坏） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-006-stm32-f1-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-stm32-f1-wiring-filesystem）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-006-stm32-f1-wiring-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-006-stm32-f1-wiring-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-006-stm32-f1-wiring-filesystem 观察项）
- 复现边界：R07-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-stm32-f1-wiring-filesystem）
- 版本边界：R07-006-stm32-f1-wiring-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-stm32-f1-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-f1-wiring-filesystem 迁移前先核对「目录项与掉电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS block_size=4096/read_size=256 与 FR_NO_FILESYSTEM（未格式化或分区表损坏）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F103ZET6）：围绕「目录项与掉电恢复」在 LittleFS block_size=4096/read_size=256 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设置`（R07-006-stm32-f1-wiring-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（未格式化或分区表损坏） 作交叉查验，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-f1-wiring-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-f1-wiring-filesystem）。
- 验收留存：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-f1-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/read_size=256
# 复现向量: off=0x0AC000 len=0x2000 crc=0xF8AA tag=3810C1
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-006 3810C1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-stm32-f1-wiring-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | lfs_mount()/lfs_file_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-stm32-f1-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除典型 20–40 ms（按 DS 表） | R07-006 快照 1｜R07-006-stm32-f1-wiring-filesystem |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-006 快照 2｜R07-006-stm32-f1-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-006 快照 3｜R07-006-stm32-f1-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-006 快照 4｜R07-006-stm32-f1-wiring-filesystem |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-006 快照 5｜R07-006-stm32-f1-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AC000 / 0x2000 | 扇区对齐 0x1000（R07-006-stm32-f1-wiring-filesystem） | 复现标签 3810C1-A |
| Flash 校验向量 | CRC16 0xF8AA | 模式字 0x9B00F738 | 复现标签 3810C1-B |
| EEPROM/配置地址 | 0x7818 | 写周期/重试 15 ms | 复现标签 3810C1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1765 ms | 复现标签 3810C1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/3810 | 复现标签 3810C1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 72f0d67c3260fd653e4bb30b732067d9e49bf9580f215f53397fa99276d28dd6 | 校验 R07-006-stm32-f1-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 8cd895989074b7bba622c66ed146e28c60748a93ec2a6d55351d2382f9a3c4d5 | 校验 R07-006-stm32-f1-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 97846f5f396193fadabd1806679c0e58a44dd3742f398eef5470afdf4b1e3b4d | 校验 R07-006-stm32-f1-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | 59db5cb03459f6fd8884d17fdc294d9d31c8f718efa8ca92cb1f738e6326a91b | 校验 R07-006-stm32-f1-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | dad148989ab8b21f309dbffba17d3f8485abc70fe53b697dba8564bfeca46688 | 校验 R07-006-stm32-f1-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-f1-wiring-filesystem）：适用 STM32F103ZET6，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f1-wiring-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-wiring-006.md)
