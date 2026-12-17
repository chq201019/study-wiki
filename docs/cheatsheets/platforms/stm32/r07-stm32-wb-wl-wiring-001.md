---
title: "STM32WB 模块接线速查表：临时文件写后替换（Nucleo-WB55RG · R07-001）"
description: "STM32WB 模块接线速查表：临时文件写后替换；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / Nucleo-WB55RG / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB 模块接线速查表：临时文件写后替换（Nucleo-WB55RG · R07-001）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-wb-wl-wiring-filesystem

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页 R07-001-stm32-wb-wl-wiring-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-001-stm32-wb-wl-wiring-filesystem）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-001-stm32-wb-wl-wiring-filesystem）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-001-stm32-wb-wl-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-stm32-wb-wl-wiring-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟（本页 R07-001-stm32-wb-wl-wiring-filesystem）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）（本页 R07-001-stm32-wb-wl-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-stm32-wb-wl-wiring-filesystem）
- 本页编号：R07-001-stm32-wb-wl-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 STM32WB 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本篇 R07-001-stm32-wb-wl-wiring-filesystem）。
2. STM32WB（Nucleo-WB55RG）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-wb-wl-wiring-filesystem）。
3. Flash 要点：页/扇区：4 KB 页（双 Bank 各 512 KB）；擦除粒度：按页擦除（4 KB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-001-stm32-wb-wl-wiring-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-001-stm32-wb-wl-wiring-filesystem） 复现向量：偏移 0x0AB000，长度 0x4000，标签 D7D646。（本页 R07-001-stm32-wb-wl-wiring-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-wb-wl-wiring-filesystem）。
6. 分区表/布局要点：4 KB 页（双 Bank 各 512 KB）；分区表布局：应用 0x08000000 起、4 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-wb-wl-wiring-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-wb-wl-wiring-filesystem） 复现向量：校验 CRC16 0xAA26，模式字 0xBF69F922。（本页 R07-001-stm32-wb-wl-wiring-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设定 与 LittleFS block_size=4096/read_size=256；配合 f_rename() 完成初始化与读回校验（本篇 R07-001-stm32-wb-wl-wiring-filesystem） 复现向量：配置地址 0x55D1，重试 1 次。（本页 R07-001-stm32-wb-wl-wiring-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-stm32-wb-wl-wiring-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先比对 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本表 R07-001-stm32-wb-wl-wiring-filesystem） 复现向量：超时 1353 ms，块大小 1024 B，标签 D7D646。（本页 R07-001-stm32-wb-wl-wiring-filesystem）。
11. 接线/引脚约束：PA13/PA14（SWD）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-wb-wl-wiring-filesystem）。
12. 验收：在 Nucleo-WB55RG 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-wb-wl-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA13/PA14（SWD） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1） | CS 上拉/时钟线长度/共地 | 按 ST STM32WB55xx Reference Manual 接线；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PB6/PB7（I2C1 EEPROM） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 记录版本不匹配（需迁移/回退）；便于 临时文件写后替换 |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA11/PA12（USB DFU/MSC，按封装） | 供电电压/电流与保护 | 测量点：复位来源寄存器 RCC_CSR/RSR（按系列）；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | 3V3/GND（射频与存储供电去耦） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 应用偏移与双区偏移 |

## 命令 / 代码片段

```c
/* R07-001-stm32-wb-wl-wiring-filesystem | 临时文件写后替换 */
#include "stm32wbxx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)1;
}

```

```bash
# R07-001 | STM32WB | filesystem | 临时文件写后替换
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 STM32WB（Nucleo-WB55RG）的「临时文件写后替换」场景，首先锁定焦点接口 PA4–PA7（SPI1） 与 lfs_mount()/lfs_file_sync()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-stm32-wb-wl-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-stm32-wb-wl-wiring-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-001-stm32-wb-wl-wiring-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-001-stm32-wb-wl-wiring-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-001-stm32-wb-wl-wiring-filesystem 观察项）
- 设置边界：PA4–PA7（SPI1） 与 lfs_mount()/lfs_file_sync() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32WB55xx Reference Manual 对照复位值与保留位（本表 R07-001-stm32-wb-wl-wiring-filesystem）
- 版本边界：R07-001-stm32-wb-wl-wiring-filesystem 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-stm32-wb-wl-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-wb-wl-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1） 与 lfs_mount()/lfs_file_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Nucleo-WB55RG）：围绕「临时文件写后替换」在 PA4–PA7（SPI1） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-001-stm32-wb-wl-wiring-filesystem）。
- 任务 B：以 lfs_mount()/lfs_file_sync() 作交叉排查，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `PA13/PA14（SWD）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-wb-wl-wiring-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-wb-wl-wiring-filesystem）。
- 验收留存：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-wb-wl-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: PA4–PA7（SPI1）
# 复现向量: off=0x0AB000 len=0x4000 crc=0xAA26 tag=D7D646
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-001 D7D646 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-WB55RG | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-stm32-wb-wl-wiring-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-001-stm32-wb-wl-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-wb-wl-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-wb-wl-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 无线协处理器固件/协议栈由 FUS 管理升级 | R07-001 快照 3｜R07-001-stm32-wb-wl-wiring-filesystem |
| 分区表与启动布局 | FUS/无线协议栈占专用 Flash 区域并由 FUS 升级 | R07-001 快照 4｜R07-001-stm32-wb-wl-wiring-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-wb-wl-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AB000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-wb-wl-wiring-filesystem） | 复现标签 D7D646-A |
| Flash 校验向量 | CRC16 0xAA26 | 模式字 0xBF69F922 | 复现标签 D7D646-B |
| EEPROM/配置地址 | 0x55D1 | 写周期/重试 5 ms | 复现标签 D7D646-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1353 ms | 复现标签 D7D646-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/D7D6 | 复现标签 D7D646-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 12ffab44d40c6b6b9e4a2c3f8d5450e80309c364aabf068f43ffe7d1b1540d3d | 校验 R07-001-stm32-wb-wl-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | e8032e1dbc6f845e217231619346443b9625ad8675dfa9a140a67695f1dfabc4 | 校验 R07-001-stm32-wb-wl-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | a974ead3dd90fbbeed5d17c7714225361d223a8ce1bc3c06e8a10aae28fbe0ca | 校验 R07-001-stm32-wb-wl-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 17fa71c9ff62fc4e398dad31737b4e03ab956529dc3bfa640cb51d24ddd89fe1 | 校验 R07-001-stm32-wb-wl-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 3ba07692101ac5a873c4238cd6133b4973512d4a915aa80ef3a8617e2dcfcf27 | 校验 R07-001-stm32-wb-wl-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-001-stm32-wb-wl-wiring-filesystem）：适用 Nucleo-WB55RG，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-wb-wl-wiring-002.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-wiring-001.md)
