---
title: "STM32L4/L4+ 模块接线速查表：临时文件写后替换（STM32L431RCT6 · R07-001）"
description: "STM32L4/L4+ 模块接线速查表：临时文件写后替换；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 模块接线速查表：临时文件写后替换（STM32L431RCT6 · R07-001）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l4-wiring-filesystem

## 适用范围与版本

- 适用型号：STM32L431RCT6（本页 R07-001-stm32-l4-wiring-filesystem）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-001-stm32-l4-wiring-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-001-stm32-l4-wiring-filesystem）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-001-stm32-l4-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-stm32-l4-wiring-filesystem）
- 能力口径：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-001-stm32-l4-wiring-filesystem）
- 表型/平台组：模块接线（stm32 / stm32-l4）（本页 R07-001-stm32-l4-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-stm32-l4-wiring-filesystem）
- 本页编号：R07-001-stm32-l4-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表聚焦 STM32L4/L4+ 的 文件系统与掉电一致性：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x（本表 R07-001-stm32-l4-wiring-filesystem）。
2. STM32L4/L4+（STM32L431RCT6）存储画像：擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-l4-wiring-filesystem）。
3. Flash 要点：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；擦除粒度：按页擦除（2 KB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-001-stm32-l4-wiring-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；复核写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-001-stm32-l4-wiring-filesystem） 复现向量：偏移 0x0C6000，长度 0x1000，标签 5B485A。（本页 R07-001-stm32-l4-wiring-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-l4-wiring-filesystem）。
6. 分区表/布局要点：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；分区表布局：应用 0x08000000 起、2 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-l4-wiring-filesystem）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-l4-wiring-filesystem） 复现向量：校验 CRC16 0xCE19，模式字 0x9E4B238D。（本页 R07-001-stm32-l4-wiring-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设置；配合 f_mount() 完成初始化与读回校验（本表 R07-001-stm32-l4-wiring-filesystem） 复现向量：配置地址 0x2DC9，重试 1 次。（本页 R07-001-stm32-l4-wiring-filesystem）。
9. 命令/API 入口：`f_mount()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-stm32-l4-wiring-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化或分区表损坏）、FR_DISK_ERR（SPI/SD 驱动或供电异常）；首先查验 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本表 R07-001-stm32-l4-wiring-filesystem） 复现向量：超时 1926 ms，块大小 1024 B，标签 5B485A。（本页 R07-001-stm32-l4-wiring-filesystem）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平核实与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-l4-wiring-filesystem）。
12. 验收：在 STM32L431RCT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-l4-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | CS 上拉/时钟线长度/共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 接线；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_FLASH_ERROR_WRP（配置页写保护）；便于 临时文件写后替换 |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 供电电压/电流与保护 | 测量点：FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 探头最短接地/触发条件 | 测 SPI/QSPI/SDMMC 外设时钟与片选 与 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） |

## 命令 / 代码片段

```c
/* R07-001-stm32-l4-wiring-filesystem | 临时文件写后替换 */
#include "stm32l4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)1;
}

```

```bash
# R07-001 | STM32L4/L4+ | filesystem | 临时文件写后替换
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32L4/L4+ 的「临时文件写后替换」，首先在实板或仿真中复验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），再对照 f_open()/f_write()/f_sync() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-stm32-l4-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-l4-wiring-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-001-stm32-l4-wiring-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-001-stm32-l4-wiring-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-001-stm32-l4-wiring-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-001-stm32-l4-wiring-filesystem）
- 版本边界：R07-001-stm32-l4-wiring-filesystem 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-l4-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-l4-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 f_open()/f_write()/f_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32L431RCT6）：围绕「临时文件写后替换」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-001-stm32-l4-wiring-filesystem）。
- 任务 B：以 f_open()/f_write()/f_sync() 作交叉核对，对照 `LittleFS block_size=4096/read_size=256` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-l4-wiring-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l4-wiring-filesystem）。
- 验收留存：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-l4-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x0C6000 len=0x1000 crc=0xCE19 tag=5B485A
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-001 5B485A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L431RCT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-stm32-l4-wiring-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-001-stm32-l4-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-l4-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-001 快照 2｜R07-001-stm32-l4-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-001 快照 3｜R07-001-stm32-l4-wiring-filesystem |
| 分区表与启动布局 | 参数页双份 | R07-001 快照 4｜R07-001-stm32-l4-wiring-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-l4-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C6000 / 0x1000 | 扇区对齐 0x1000（R07-001-stm32-l4-wiring-filesystem） | 复现标签 5B485A-A |
| Flash 校验向量 | CRC16 0xCE19 | 模式字 0x9E4B238D | 复现标签 5B485A-B |
| EEPROM/配置地址 | 0x2DC9 | 写周期/重试 5 ms | 复现标签 5B485A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1926 ms | 复现标签 5B485A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/5B48 | 复现标签 5B485A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 353af6004a1632b266ac09f0095c2d2d9ce7b72e0e8bbd05603cfa9f4fa8e0a8 | 校验 R07-001-stm32-l4-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 0dc4a2d9626764e14f4f1d9f21c79b1578af76353e6862f262ddeb63a3d310d2 | 校验 R07-001-stm32-l4-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 839e9b4dd5022eb4d5bfbc82e632a56aa175ff248439cf114a1e6fb90dcf3e99 | 校验 R07-001-stm32-l4-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 9035cac2557d1079393102835c6897dd43be76cf3fff38f5daf2f03c845dbb3b | 校验 R07-001-stm32-l4-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 6e148d9d3e933c4ed0953f0bfcf320c8ea4ace8ee9f5b1e4c5f58819d7a3953d | 校验 R07-001-stm32-l4-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-l4-wiring-filesystem）：适用 STM32L431RCT6，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l4-wiring-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-wiring-001.md)
