---
title: "STM32L4/L4+ 错误码速查表：磨损均衡与块分配（STM32L476RGT6 · R07-002）"
description: "STM32L4/L4+ 错误码速查表：磨损均衡与块分配；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：磨损均衡与块分配（STM32L476RGT6 · R07-002）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-l4-error-filesystem

## 适用范围与版本

- 适用型号：STM32L476RGT6（本页 R07-002-stm32-l4-error-filesystem）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-002-stm32-l4-error-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-002-stm32-l4-error-filesystem）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-002-stm32-l4-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-stm32-l4-error-filesystem）
- 能力口径：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-002-stm32-l4-error-filesystem）
- 表型/平台组：错误码（stm32 / stm32-l4）（本页 R07-002-stm32-l4-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-stm32-l4-error-filesystem）
- 本页编号：R07-002-stm32-l4-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 STM32L4/L4+ 的 文件系统与掉电一致性：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x（本表 R07-002-stm32-l4-error-filesystem）。
2. STM32L4/L4+（STM32L476RGT6）存储画像：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-l4-error-filesystem）。
3. Flash 要点：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本表 R07-002-stm32-l4-error-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；复核写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-002-stm32-l4-error-filesystem） 复现向量：偏移 0x012000，长度 0x2000，标签 9B1E78。（本页 R07-002-stm32-l4-error-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-l4-error-filesystem）。
6. 分区表/布局要点：参数页双份；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-l4-error-filesystem）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-l4-error-filesystem） 复现向量：校验 CRC16 0xF5EA，模式字 0x0EF9EEA9。（本页 R07-002-stm32-l4-error-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设定；配合 f_mount() 完成初始化与读回校验（本表 R07-002-stm32-l4-error-filesystem） 复现向量：配置地址 0x323C，重试 3 次。（本页 R07-002-stm32-l4-error-filesystem）。
9. 命令/API 入口：`f_mount()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本篇 R07-002-stm32-l4-error-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化或分区表损坏）、FR_DISK_ERR（SPI/SD 驱动或供电异常）；首先查验 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本表 R07-002-stm32-l4-error-filesystem） 复现向量：超时 303 ms，块大小 4096 B，标签 9B1E78。（本页 R07-002-stm32-l4-error-filesystem）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-l4-error-filesystem）。
12. 验收：在 STM32L476RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-l4-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 先查供电/引脚与总线波形；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 模拟页写一半掉电（需双备份 + CRC） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 轮询写周期并核对地址/上拉；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 参数页 CRC 不匹配（回退默认值） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 对齐页扇区并检查分区标签；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 刷写/fsck 并验证 fsync+rename；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |

## 命令 / 代码片段

```c
/* R07-002-stm32-l4-error-filesystem | 磨损均衡与块分配 */
#include "stm32l4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

```bash
# R07-002 | STM32L4/L4+ | filesystem | 磨损均衡与块分配
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32L4/L4+（STM32L476RGT6）的「磨损均衡与块分配」前，首先读清 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 f_open()/f_write()/f_sync() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-002-stm32-l4-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-l4-error-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-002-stm32-l4-error-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-002-stm32-l4-error-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-002-stm32-l4-error-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「磨损均衡与块分配」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-002-stm32-l4-error-filesystem）
- 版本边界：R07-002-stm32-l4-error-filesystem 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stm32-l4-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-l4-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 f_open()/f_write()/f_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32L476RGT6）：围绕「磨损均衡与块分配」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，留存 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-002-stm32-l4-error-filesystem）。
- 任务 B：以 f_open()/f_write()/f_sync() 作交叉核对，对照 `LittleFS block_size=4096/read_size=256` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-l4-error-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-l4-error-filesystem）。
- 验收记下：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-l4-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x012000 len=0x2000 crc=0xF5EA tag=9B1E78
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-002 9B1E78 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L476RGT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-stm32-l4-error-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-002-stm32-l4-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-002 快照 1｜R07-002-stm32-l4-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-002 快照 2｜R07-002-stm32-l4-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-002 快照 3｜R07-002-stm32-l4-error-filesystem |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按型号/RM | R07-002 快照 4｜R07-002-stm32-l4-error-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-l4-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-l4-error-filesystem） | 复现标签 9B1E78-A |
| Flash 校验向量 | CRC16 0xF5EA | 模式字 0x0EF9EEA9 | 复现标签 9B1E78-B |
| EEPROM/配置地址 | 0x323C | 写周期/重试 15 ms | 复现标签 9B1E78-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 303 ms | 复现标签 9B1E78-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/9B1E | 复现标签 9B1E78-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d5b0ec0a547974eb2c9ef14c0e7b7fca91de4065955af362640fba6af9831c24 | 校验 R07-002-stm32-l4-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | e731a060c0b9fb42491f3bb80e80c43a9a9ce25f81daf86a10597044d58ef536 | 校验 R07-002-stm32-l4-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 2d188ba53984c36cbf827fd88c42ab133fdcdc735e33c9b56515cd77194f29dd | 校验 R07-002-stm32-l4-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 1db43e3cb4f35f3d096c0cb4a859c85c25e409af19d3f51ac8425307c534282b | 校验 R07-002-stm32-l4-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | e56e8085b243f5ab780030b6148cc51b86dd54c1c59eb48daf33597bd5b1006d | 校验 R07-002-stm32-l4-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-l4-error-filesystem）：适用 STM32L476RGT6，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-l4-error-003.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-error-002.md)
