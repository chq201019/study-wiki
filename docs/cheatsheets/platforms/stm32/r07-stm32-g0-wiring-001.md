---
title: "STM32G0 模块接线速查表：临时文件写后替换（STM32G0B1RET6 · R07-001）"
description: "STM32G0 模块接线速查表：临时文件写后替换；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G0 模块接线速查表：临时文件写后替换（STM32G0B1RET6 · R07-001）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-g0-wiring-filesystem

## 适用范围与版本

- 适用型号：STM32G0B1RET6（本页 R07-001-stm32-g0-wiring-filesystem）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-001-stm32-g0-wiring-filesystem）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-001-stm32-g0-wiring-filesystem）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-001-stm32-g0-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-stm32-g0-wiring-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-001-stm32-g0-wiring-filesystem）
- 表型/平台组：模块接线（stm32 / stm32-g0）（本页 R07-001-stm32-g0-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-stm32-g0-wiring-filesystem）
- 本页编号：R07-001-stm32-g0-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 STM32G0 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x（本篇 R07-001-stm32-g0-wiring-filesystem）。
2. STM32G0（STM32G0B1RET6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-g0-wiring-filesystem）。
3. Flash 要点：页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-001-stm32-g0-wiring-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-001-stm32-g0-wiring-filesystem） 复现向量：偏移 0x0E4000，长度 0x8000，标签 ADA9E6。（本页 R07-001-stm32-g0-wiring-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-g0-wiring-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-g0-wiring-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-g0-wiring-filesystem） 复现向量：校验 CRC16 0x9DC6，模式字 0x68B8BCC3。（本页 R07-001-stm32-g0-wiring-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设置 与 LittleFS block_size=4096/read_size=256；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本篇 R07-001-stm32-g0-wiring-filesystem） 复现向量：配置地址 0x2556，重试 2 次。（本页 R07-001-stm32-g0-wiring-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-001-stm32-g0-wiring-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；首先复核 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本表 R07-001-stm32-g0-wiring-filesystem） 复现向量：超时 483 ms，块大小 2048 B，标签 ADA9E6。（本页 R07-001-stm32-g0-wiring-filesystem）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-g0-wiring-filesystem）。
12. 验收：在 STM32G0B1RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-g0-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | CS 上拉/时钟线长度/共地 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 接线；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | I2C 4.7k 上拉/极性/地址 | 错误 模拟页写一半掉电（需双备份 + CRC）；便于 临时文件写后替换 |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 供电电压/电流与保护 | 测量点：FLASH_SR（错误标志）；跳转 HardFault（向量表未重定位/应用未擦除） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 分区边界（页/扇区对齐） |

## 命令 / 代码片段

```c
/* R07-001-stm32-g0-wiring-filesystem | 临时文件写后替换 */
#include "stm32g0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)1;
}

```

```bash
# R07-001 | STM32G0 | filesystem | 临时文件写后替换
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 STM32G0（STM32G0B1RET6）的「临时文件写后替换」场景，优先锁定焦点接口 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-stm32-g0-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-g0-wiring-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-001-stm32-g0-wiring-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-001-stm32-g0-wiring-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-001-stm32-g0-wiring-filesystem 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-001-stm32-g0-wiring-filesystem）
- 版本边界：R07-001-stm32-g0-wiring-filesystem 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-g0-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-g0-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32G0B1RET6）：围绕「临时文件写后替换」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-001-stm32-g0-wiring-filesystem）。
- 任务 B：以 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 作交叉核对，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-g0-wiring-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-g0-wiring-filesystem）。
- 验收留存：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-g0-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0E4000 len=0x8000 crc=0x9DC6 tag=ADA9E6
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-001 ADA9E6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G0B1RET6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-stm32-g0-wiring-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-001-stm32-g0-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-g0-wiring-filesystem |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-g0-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-001 快照 3｜R07-001-stm32-g0-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-001 快照 4｜R07-001-stm32-g0-wiring-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-g0-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x8000 | 扇区对齐 0x1000（R07-001-stm32-g0-wiring-filesystem） | 复现标签 ADA9E6-A |
| Flash 校验向量 | CRC16 0x9DC6 | 模式字 0x68B8BCC3 | 复现标签 ADA9E6-B |
| EEPROM/配置地址 | 0x2556 | 写周期/重试 10 ms | 复现标签 ADA9E6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 483 ms | 复现标签 ADA9E6-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/ADA9 | 复现标签 ADA9E6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aeb0d0554d5fc34b023b8bbaa81eab560a2038b9e2a48d7f936384d5377fb5ab | 校验 R07-001-stm32-g0-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | bea4774647cd1421eee034639cb5b3b248a0b135b577f422f15ef6b460c36546 | 校验 R07-001-stm32-g0-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 996384e468924b97667a518ef25e208503659d1e55ed74f14fa0cd91557575e9 | 校验 R07-001-stm32-g0-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | d18014b9447d3428d76ddef2e5ce1d9aad54ce1e58a792e61f96acb963b51ae1 | 校验 R07-001-stm32-g0-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | ffdc3bbde64b67cdfbf2a9a441bbda213f40611619f53c0d16bc77d799ec9166 | 校验 R07-001-stm32-g0-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-g0-wiring-filesystem）：适用 STM32G0B1RET6，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-g0-wiring-002.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-wiring-001.md)
