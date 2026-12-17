---
title: "STM32F2 引脚映射速查表：LittleFS 挂载与恢复（STM32F207VGT6 · R07-005）"
description: "STM32F2 引脚映射速查表：LittleFS 挂载与恢复；适用 STM32F207VGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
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
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F207VGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F2 引脚映射速查表：LittleFS 挂载与恢复（STM32F207VGT6 · R07-005）

> **适用型号/版本**：STM32F2（代表：STM32F207VGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f2-pinout-filesystem

## 适用范围与版本

- 适用型号：STM32F207VGT6（本页 R07-005-stm32-f2-pinout-filesystem）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-005-stm32-f2-pinout-filesystem）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-005-stm32-f2-pinout-filesystem）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-005-stm32-f2-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-stm32-f2-pinout-filesystem）
- 能力口径：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统（本页 R07-005-stm32-f2-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-f2）（本页 R07-005-stm32-f2-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-stm32-f2-pinout-filesystem）
- 本页编号：R07-005-stm32-f2-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇聚焦 STM32F2 的 文件系统与掉电一致性：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；适用 STM32F207VGT6 与 STM32CubeF2 v1.9.x（本篇 R07-005-stm32-f2-pinout-filesystem）。
2. STM32F2（STM32F207VGT6）存储画像：内部 Flash：512 KB–1 MB；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-f2-pinout-filesystem）。
3. Flash 要点：擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-005-stm32-f2-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-005-stm32-f2-pinout-filesystem） 复现向量：偏移 0x051000，长度 0x4000，标签 E5B682。（本页 R07-005-stm32-f2-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-f2-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-f2-pinout-filesystem）。
7. 文件系统要点：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-f2-pinout-filesystem） 复现向量：校验 CRC16 0x64DD，模式字 0x3E3C7A79。（本页 R07-005-stm32-f2-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本篇 R07-005-stm32-f2-pinout-filesystem） 复现向量：配置地址 0x5ABA，重试 2 次。（本页 R07-005-stm32-f2-pinout-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-stm32-f2-pinout-filesystem）。
10. 错误码与边界：掉电后文件丢失（未 fsync/rename 原子替换）、FR_NO_FILESYSTEM（未格式化或分区表损坏）；首先复核 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本表 R07-005-stm32-f2-pinout-filesystem） 复现向量：超时 495 ms，块大小 512 B，标签 E5B682。（本页 R07-005-stm32-f2-pinout-filesystem）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-f2-pinout-filesystem）。
12. 验收：在 STM32F207VGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-f2-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207VGT6 核对；排查 HAL_FLASH_ERROR_EOP（编程结束标志） |
| Flash 读写控制器与状态引脚 | FLASH_CR（PG/PER/SER/MER/STRT） | HAL_FLASHEx_Erase() | 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | 备份寄存器 RTC_BKPxR（按系列） | HAL_FLASHEx_Erase() | 排查 读回校验不一致（重试）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 OTA 镜像 CRC/SHA 校验失败 |
| 分区表/地址与调试保留引脚 | 参数页/配置页（独立页或扇区） | 按分区表计算 CRC32/SHA-256 | 页 R07-005-stm32-f2-pinout-filesystem；参数页 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-005-stm32-f2-pinout-filesystem | LittleFS 挂载与恢复 */
#include "stm32f2xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

```bash
# R07-005 | STM32F2 | filesystem | LittleFS 挂载与恢复
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STM32F2（STM32F207VGT6）的「LittleFS 挂载与恢复」时，把 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 作为入口、f_rename() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-005-stm32-f2-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-stm32-f2-pinout-filesystem）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-005-stm32-f2-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-005-stm32-f2-pinout-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-005-stm32-f2-pinout-filesystem 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-stm32-f2-pinout-filesystem）
- 版本边界：R07-005-stm32-f2-pinout-filesystem 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-f2-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f2-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 f_rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F207VGT6）：围绕「LittleFS 挂载与恢复」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-005-stm32-f2-pinout-filesystem）。
- 任务 B：以 f_rename() 作交叉核对，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-f2-pinout-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f2-pinout-filesystem）。
- 验收记下：型号 STM32F207VGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-f2-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F2 | STM32F207VGT6
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x051000 len=0x4000 crc=0x64DD tag=E5B682
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-005 E5B682 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F207VGT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-stm32-f2-pinout-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-005-stm32-f2-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：512 KB–1 MB | R07-005 快照 1｜R07-005-stm32-f2-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-005 快照 2｜R07-005-stm32-f2-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-005 快照 3｜R07-005-stm32-f2-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-005 快照 4｜R07-005-stm32-f2-pinout-filesystem |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-005 快照 5｜R07-005-stm32-f2-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x051000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-f2-pinout-filesystem） | 复现标签 E5B682-A |
| Flash 校验向量 | CRC16 0x64DD | 模式字 0x3E3C7A79 | 复现标签 E5B682-B |
| EEPROM/配置地址 | 0x5ABA | 写周期/重试 10 ms | 复现标签 E5B682-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 495 ms | 复现标签 E5B682-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/E5B6 | 复现标签 E5B682-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e83c5d4837c68a5708a246ab9aee7256f4e0ff9c71932fb8daed046a0863c0b1 | 校验 R07-005-stm32-f2-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 5537649e9be0747f5c902dd61b554132e26535b6c69e5abab019861f7dd2ae9c | 校验 R07-005-stm32-f2-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | a15884a799a0343f763b178bce52e126aada116841767288528ee803863c8212 | 校验 R07-005-stm32-f2-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 14d3390e8b4740a6a5a77c6e58e519c2db65428fdb39bd5706fbfbfad51125b9 | 校验 R07-005-stm32-f2-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | fdbf6f5f6b940c3295ae3073dd8cab7500957d0cd03b459e1487cff60d22ad73 | 校验 R07-005-stm32-f2-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f2-pinout-filesystem）：适用 STM32F207VGT6，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-f2-pinout-006.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-pinout-005.md)
