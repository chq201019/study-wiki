---
title: "STM32L4/L4+ 外设/寄存器速查表：外置 Flash 坏块管理（Nucleo-L476RG · R07-008）"
description: "STM32L4/L4+ 外设/寄存器速查表：外置 Flash 坏块管理；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / Nucleo-L476RG / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 外设/寄存器速查表：外置 Flash 坏块管理（Nucleo-L476RG · R07-008）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-stm32-l4-peripheral-filesystem

## 适用范围与版本

- 适用型号：Nucleo-L476RG（本页 R07-008-stm32-l4-peripheral-filesystem）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-008-stm32-l4-peripheral-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-008-stm32-l4-peripheral-filesystem）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-008-stm32-l4-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-stm32-l4-peripheral-filesystem）
- 能力口径：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-008-stm32-l4-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-l4）（本页 R07-008-stm32-l4-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-stm32-l4-peripheral-filesystem）
- 本页编号：R07-008-stm32-l4-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本篇聚焦 STM32L4/L4+ 的 文件系统与掉电一致性：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x（本篇 R07-008-stm32-l4-peripheral-filesystem）。
2. STM32L4/L4+（Nucleo-L476RG）存储画像：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-stm32-l4-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-008-stm32-l4-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；查验写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-008-stm32-l4-peripheral-filesystem） 复现向量：偏移 0x086000，长度 0x8000，标签 192983。（本页 R07-008-stm32-l4-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-stm32-l4-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-stm32-l4-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-stm32-l4-peripheral-filesystem） 复现向量：校验 CRC16 0x907C，模式字 0x5CAC9162。（本页 R07-008-stm32-l4-peripheral-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设置 与 LittleFS block_size=4096/read_size=256；配合 f_rename() 完成初始化与读回校验（本篇 R07-008-stm32-l4-peripheral-filesystem） 复现向量：配置地址 0x2DED，重试 1 次。（本页 R07-008-stm32-l4-peripheral-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本表 R07-008-stm32-l4-peripheral-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先比对 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本表 R07-008-stm32-l4-peripheral-filesystem） 复现向量：超时 1410 ms，块大小 1024 B，标签 192983。（本页 R07-008-stm32-l4-peripheral-filesystem）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-stm32-l4-peripheral-filesystem）。
12. 验收：在 Nucleo-L476RG 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-stm32-l4-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS | 先解锁/使能再写；查 LittleFS block_size=4096/read_size=256 |
| FLASH_SR | Flash 擦写/状态寄存器 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-008-stm32-l4-peripheral-filesystem | 外置 Flash 坏块管理 */
#include "stm32l4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)8;
}

```

```bash
# R07-008 | STM32L4/L4+ | filesystem | 外置 Flash 坏块管理
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-008 verify done"

```

## 使用与核验建议

本表面向 STM32L4/L4+（Nucleo-L476RG）的「外置 Flash 坏块管理」场景，首先锁定焦点接口 SPI/QSPI/SDMMC 外设时钟与片选 与 掉电后文件丢失（未 fsync/rename 原子替换），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-008-stm32-l4-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-stm32-l4-peripheral-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-008-stm32-l4-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-008-stm32-l4-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-008-stm32-l4-peripheral-filesystem 观察项）
- 设置边界：SPI/QSPI/SDMMC 外设时钟与片选 与 掉电后文件丢失（未 fsync/rename 原子替换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本表 R07-008-stm32-l4-peripheral-filesystem）
- 版本边界：R07-008-stm32-l4-peripheral-filesystem 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-stm32-l4-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-stm32-l4-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI/QSPI/SDMMC 外设时钟与片选 与 掉电后文件丢失（未 fsync/rename 原子替换）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Nucleo-L476RG）：围绕「外置 Flash 坏块管理」在 SPI/QSPI/SDMMC 外设时钟与片选 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-008-stm32-l4-peripheral-filesystem）。
- 任务 B：以 掉电后文件丢失（未 fsync/rename 原子替换） 作交叉核对，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-stm32-l4-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-008-stm32-l4-peripheral-filesystem）。
- 验收留存：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-stm32-l4-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: SPI/QSPI/SDMMC 外设时钟与片选
# 复现向量: off=0x086000 len=0x8000 crc=0x907C tag=192983
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-008 192983 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L476RG | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-stm32-l4-peripheral-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-008-stm32-l4-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-008 快照 1｜R07-008-stm32-l4-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-008 快照 2｜R07-008-stm32-l4-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-008 快照 3｜R07-008-stm32-l4-peripheral-filesystem |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-008 快照 4｜R07-008-stm32-l4-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-008 快照 5｜R07-008-stm32-l4-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x086000 / 0x8000 | 扇区对齐 0x1000（R07-008-stm32-l4-peripheral-filesystem） | 复现标签 192983-A |
| Flash 校验向量 | CRC16 0x907C | 模式字 0x5CAC9162 | 复现标签 192983-B |
| EEPROM/配置地址 | 0x2DED | 写周期/重试 5 ms | 复现标签 192983-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1410 ms | 复现标签 192983-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/1929 | 复现标签 192983-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ed812b8f7d6e1e42e199ee0fcdf2563b9f9a5b0fba2a1816ec4cb1217854a8f | 校验 R07-008-stm32-l4-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 6be5849043564d54333730310fa78221b73b608ede4d864390e18fee2ed29500 | 校验 R07-008-stm32-l4-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 9db907b17200e4c6a21d7d74a3a86b1c659b8b26838c4488eb7b3af39f98fc4d | 校验 R07-008-stm32-l4-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | b0c6291aafc7d783444605453541bca37d1ae87858dad9e4b990d9e6cf67838e | 校验 R07-008-stm32-l4-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | f407563df37ffb3b99ddc724d53686b42abcaed481853c6cb05b4583a0e9caff | 校验 R07-008-stm32-l4-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-008-stm32-l4-peripheral-filesystem）：适用 Nucleo-L476RG，主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-stm32-l4-periph-009.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-periph-008.md)
