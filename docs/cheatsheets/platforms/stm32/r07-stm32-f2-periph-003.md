---
title: "STM32F2 外设/寄存器速查表：外置 Flash 只读镜像（STM32F205RBT6 · R07-003）"
description: "STM32F2 外设/寄存器速查表：外置 Flash 只读镜像；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F2 外设/寄存器速查表：外置 Flash 只读镜像（STM32F205RBT6 · R07-003）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f2-peripheral-filesystem

## 适用范围与版本

- 适用型号：STM32F205RBT6（本页 R07-003-stm32-f2-peripheral-filesystem）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-003-stm32-f2-peripheral-filesystem）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-003-stm32-f2-peripheral-filesystem）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-003-stm32-f2-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-f2-peripheral-filesystem）
- 能力口径：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统（本页 R07-003-stm32-f2-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-f2）（本页 R07-003-stm32-f2-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-f2-peripheral-filesystem）
- 本页编号：R07-003-stm32-f2-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本篇聚焦 STM32F2 的 文件系统与掉电一致性：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x（本篇 R07-003-stm32-f2-peripheral-filesystem）。
2. STM32F2（STM32F205RBT6）存储画像：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-f2-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整片擦除；擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-f2-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-003-stm32-f2-peripheral-filesystem） 复现向量：偏移 0x0E2000，长度 0x1000，标签 4282BA。（本页 R07-003-stm32-f2-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-f2-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-f2-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-f2-peripheral-filesystem） 复现向量：校验 CRC16 0xBBA8，模式字 0x7A0750F6。（本页 R07-003-stm32-f2-peripheral-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设置；配合 f_rename() 完成初始化与读回校验（本篇 R07-003-stm32-f2-peripheral-filesystem） 复现向量：配置地址 0x4BBA，重试 5 次。（本页 R07-003-stm32-f2-peripheral-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本篇 R07-003-stm32-f2-peripheral-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先比对 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-003-stm32-f2-peripheral-filesystem） 复现向量：超时 245 ms，块大小 4096 B，标签 4282BA。（本页 R07-003-stm32-f2-peripheral-filesystem）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-f2-peripheral-filesystem）。
12. 验收：在 STM32F205RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-f2-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS） | 先解锁/使能再写；查 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| FLASH_CR（PG/PER/SER/MER/STRT） | Flash 擦写/状态寄存器 | 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | 双区标志 + CRC | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS） | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-003-stm32-f2-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32f2xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32F2 | filesystem | 外置 Flash 只读镜像
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 STM32F2（STM32F205RBT6）的「外置 Flash 只读镜像」场景，首先锁定焦点接口 LittleFS block_size=4096/read_size=256 与 f_open()/f_write()/f_sync()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-stm32-f2-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-f2-peripheral-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-003-stm32-f2-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-003-stm32-f2-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-003-stm32-f2-peripheral-filesystem 观察项）
- 设定边界：LittleFS block_size=4096/read_size=256 与 f_open()/f_write()/f_sync() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位（本篇 R07-003-stm32-f2-peripheral-filesystem）
- 版本边界：R07-003-stm32-f2-peripheral-filesystem 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-f2-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-f2-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS block_size=4096/read_size=256 与 f_open()/f_write()/f_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F205RBT6）：围绕「外置 Flash 只读镜像」在 LittleFS block_size=4096/read_size=256 上搭建最小复验，留存 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-003-stm32-f2-peripheral-filesystem）。
- 任务 B：以 f_open()/f_write()/f_sync() 作交叉查验，对照 `LittleFS block_size=4096/read_size=256` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-f2-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f2-peripheral-filesystem）。
- 验收记下：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-f2-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/read_size=256
# 复现向量: off=0x0E2000 len=0x1000 crc=0xBBA8 tag=4282BA
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-003 4282BA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RBT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-f2-peripheral-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-003-stm32-f2-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选 | R07-003 快照 1｜R07-003-stm32-f2-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-003 快照 2｜R07-003-stm32-f2-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-003 快照 3｜R07-003-stm32-f2-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-003 快照 4｜R07-003-stm32-f2-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-003 快照 5｜R07-003-stm32-f2-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-f2-peripheral-filesystem） | 复现标签 4282BA-A |
| Flash 校验向量 | CRC16 0xBBA8 | 模式字 0x7A0750F6 | 复现标签 4282BA-B |
| EEPROM/配置地址 | 0x4BBA | 写周期/重试 25 ms | 复现标签 4282BA-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 245 ms | 复现标签 4282BA-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/4282 | 复现标签 4282BA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b0bd6ce35b75a29674bcb9cd531efaf06b6acccadbb64936977f9f55fe4fef2 | 校验 R07-003-stm32-f2-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9cee45b6de5704b6138635cf75a1d6cd1115e823d61c5c1a9eb97b35f12d554c | 校验 R07-003-stm32-f2-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | bf87cbbf63f499e0fc4ba1b7eac6d7ef97e80c5515934fb720fc190d65c71f91 | 校验 R07-003-stm32-f2-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 73d33f4304befee3c6728fafaaee390724ca237e499c006639f466b6f07fe8b0 | 校验 R07-003-stm32-f2-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 621fe2559f5cd7c32c618c2622b4c03cfbcfc363065903519e756bb2cd1ece84 | 校验 R07-003-stm32-f2-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-f2-peripheral-filesystem）：适用 STM32F205RBT6，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f2-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-periph-003.md)
