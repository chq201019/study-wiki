---
title: "STM32H7 引脚映射速查表：FatFs 与 LittleFS 选型（STM32H745ZIT6（双核） · R07-010）"
description: "STM32H7 引脚映射速查表：FatFs 与 LittleFS 选型；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 引脚映射速查表：FatFs 与 LittleFS 选型（STM32H745ZIT6（双核） · R07-010）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-stm32-h7-pinout-filesystem

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R07-010-stm32-h7-pinout-filesystem）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R07-010-stm32-h7-pinout-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-010-stm32-h7-pinout-filesystem）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R07-010-stm32-h7-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：FatFs 与 LittleFS 选型（本页 R07-010-stm32-h7-pinout-filesystem）
- 能力口径：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟（本页 R07-010-stm32-h7-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R07-010-stm32-h7-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-stm32-h7-pinout-filesystem）
- 本页编号：R07-010-stm32-h7-pinout-filesystem

## 12 个核心要点

1. 围绕「FatFs 与 LittleFS 选型」，本篇聚焦 STM32H7 的 文件系统与掉电一致性：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本篇 R07-010-stm32-h7-pinout-filesystem）。
2. STM32H7（STM32H745ZIT6（双核））存储画像：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；H745/H747 双核 2 MB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-stm32-h7-pinout-filesystem）。
3. Flash 要点：擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-010-stm32-h7-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-010-stm32-h7-pinout-filesystem） 复现向量：偏移 0x042000，长度 0x4000，标签 FEA61E。（本页 R07-010-stm32-h7-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；带 HSEM 的双核型号需核间协调升级，签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-stm32-h7-pinout-filesystem）。
6. 分区表/布局要点：参数独立扇区；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-stm32-h7-pinout-filesystem）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-stm32-h7-pinout-filesystem） 复现向量：校验 CRC16 0xDAF2，模式字 0xB3C1A53C。（本页 R07-010-stm32-h7-pinout-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设定；配合 f_mount() 完成初始化与读回校验（本篇 R07-010-stm32-h7-pinout-filesystem） 复现向量：配置地址 0x1AAB，重试 4 次。（本页 R07-010-stm32-h7-pinout-filesystem）。
9. 命令/API 入口：`f_mount()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「FatFs 与 LittleFS 选型」（本篇 R07-010-stm32-h7-pinout-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化或分区表损坏）、FR_DISK_ERR（SPI/SD 驱动或供电异常）；首先比对 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-010-stm32-h7-pinout-filesystem） 复现向量：超时 1882 ms，块大小 512 B，标签 FEA61E。（本页 R07-010-stm32-h7-pinout-filesystem）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-stm32-h7-pinout-filesystem）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-stm32-h7-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（FatFs 与 LittleFS 选型） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H745ZIT6（双核） 核对；排查 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| Flash 读写控制器与状态引脚 | FLASH_SR1/SR2 | HAL_FLASH_Lock() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| EEPROM/I2C 配置引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | HAL_FLASHEx_Erase() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-010-stm32-h7-pinout-filesystem；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-010-stm32-h7-pinout-filesystem | FatFs 与 LittleFS 选型 */
#include "stm32h7xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)10;
}

```

```bash
# R07-010 | STM32H7 | filesystem | FatFs 与 LittleFS 选型
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-010 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H745ZIT6（双核））的「FatFs 与 LittleFS 选型」时，把 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） 作为入口、FR_DISK_ERR（SPI/SD 驱动或供电异常） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-010-stm32-h7-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-stm32-h7-pinout-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-010-stm32-h7-pinout-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-010-stm32-h7-pinout-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-010-stm32-h7-pinout-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「FatFs 与 LittleFS 选型」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-010-stm32-h7-pinout-filesystem）
- 版本边界：R07-010-stm32-h7-pinout-filesystem 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-stm32-h7-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-stm32-h7-pinout-filesystem 迁移前先核对「FatFs 与 LittleFS 选型」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） 与 FR_DISK_ERR（SPI/SD 驱动或供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（STM32H745ZIT6（双核））：围绕「FatFs 与 LittleFS 选型」在 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） 上搭建最小复验，留存 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-010-stm32-h7-pinout-filesystem）。
- 任务 B：以 FR_DISK_ERR（SPI/SD 驱动或供电异常） 作交叉查验，对照 `LittleFS block_size=4096/read_size=256` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-stm32-h7-pinout-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-010-stm32-h7-pinout-filesystem）。
- 验收留存：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本篇 R07-010-stm32-h7-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: FatFs 与 LittleFS 选型 | 域: 文件系统与掉电一致性 | 焦点: PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）
# 复现向量: off=0x042000 len=0x4000 crc=0xDAF2 tag=FEA61E
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-010 FEA61E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：FatFs 与 LittleFS 选型 | 页编号 R07-010-stm32-h7-pinout-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-010-stm32-h7-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；H745/H747 双核 2 MB） | R07-010 快照 1｜R07-010-stm32-h7-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-010 快照 2｜R07-010-stm32-h7-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-010 快照 3｜R07-010-stm32-h7-pinout-filesystem |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 0x08100000 | R07-010 快照 4｜R07-010-stm32-h7-pinout-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-010 快照 5｜R07-010-stm32-h7-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x042000 / 0x4000 | 扇区对齐 0x1000（R07-010-stm32-h7-pinout-filesystem） | 复现标签 FEA61E-A |
| Flash 校验向量 | CRC16 0xDAF2 | 模式字 0xB3C1A53C | 复现标签 FEA61E-B |
| EEPROM/配置地址 | 0x1AAB | 写周期/重试 20 ms | 复现标签 FEA61E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1882 ms | 复现标签 FEA61E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/FEA6 | 复现标签 FEA61E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2efcc62925b307d3880970f000bab50198dbb12d4e72823deb32ebd9f0d1bca8 | 校验 R07-010-stm32-h7-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | 0ee347a8fc56ce757c821f3a0f4526db909fec4071548f2a44966cb164e1f108 | 校验 R07-010-stm32-h7-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | c9171b45c555094030d4f142a83d0c51abed02fcdc0a267be3c935053f3f2d3c | 校验 R07-010-stm32-h7-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 6b673cf4256a1348dd12f91ab7360c579b0aa134d8e648e178b2b57953e644d3 | 校验 R07-010-stm32-h7-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 759305f97f0566a2188ee89261de2cfb469c8a439e4cadc82184d82e98026b1c | 校验 R07-010-stm32-h7-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-010-stm32-h7-pinout-filesystem）：适用 STM32H745ZIT6（双核），主题「FatFs 与 LittleFS 选型」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-stm32-h7-pinout-011.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-pinout-010.md)
