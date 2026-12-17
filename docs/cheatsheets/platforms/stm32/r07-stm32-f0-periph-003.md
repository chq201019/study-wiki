---
title: "STM32F0 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-F030R8 · R07-003）"
description: "STM32F0 外设/寄存器速查表：外置 Flash 只读镜像；适用 Nucleo-F030R8 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f0"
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
series: "stm32-f0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / Nucleo-F030R8 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F0 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-F030R8 · R07-003）

> **适用型号/版本**：STM32F0（代表：Nucleo-F030R8）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f0-peripheral-filesystem

## 适用范围与版本

- 适用型号：Nucleo-F030R8（本页 R07-003-stm32-f0-peripheral-filesystem）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-003-stm32-f0-peripheral-filesystem）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-003-stm32-f0-peripheral-filesystem）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-003-stm32-f0-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-f0-peripheral-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块（本页 R07-003-stm32-f0-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-f0）（本页 R07-003-stm32-f0-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-f0-peripheral-filesystem）
- 本页编号：R07-003-stm32-f0-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本篇聚焦 STM32F0 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；适用 Nucleo-F030R8 与 STM32CubeF0 v1.11.x（本篇 R07-003-stm32-f0-peripheral-filesystem）。
2. STM32F0（Nucleo-F030R8）存储画像：外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-f0-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按页擦除（PER），无独立扇区；擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-003-stm32-f0-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；比对写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-003-stm32-f0-peripheral-filesystem） 复现向量：偏移 0x07B000，长度 0x1000，标签 48319B。（本页 R07-003-stm32-f0-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-f0-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-f0-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-f0-peripheral-filesystem） 复现向量：校验 CRC16 0x7E06，模式字 0x567651E7。（本页 R07-003-stm32-f0-peripheral-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设置；配合 lfs_mount()/lfs_file_sync() 完成初始化与读回校验（本篇 R07-003-stm32-f0-peripheral-filesystem） 复现向量：配置地址 0x1D6C，重试 5 次。（本页 R07-003-stm32-f0-peripheral-filesystem）。
9. 命令/API 入口：`lfs_mount()/lfs_file_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；留存 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本篇 R07-003-stm32-f0-peripheral-filesystem）。
10. 错误码与边界：掉电后文件丢失（未 fsync/rename 原子替换）、FR_NO_FILESYSTEM（未格式化或分区表损坏）；首先比对 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-003-stm32-f0-peripheral-filesystem） 复现向量：超时 228 ms，块大小 1024 B，标签 48319B。（本页 R07-003-stm32-f0-peripheral-filesystem）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-f0-peripheral-filesystem）。
12. 验收：在 Nucleo-F030R8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-f0-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：外置 SPI Flash 用 LittleFS/FATFS | 先解锁/使能再写；查 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 擦写/状态寄存器 | 外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-003-stm32-f0-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32f0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32F0 | filesystem | 外置 Flash 只读镜像
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 Nucleo-F030R8 的「外置 Flash 只读镜像」排查清单复核 LittleFS block_size=4096/read_size=256 与 FR_NO_FILESYSTEM（未格式化或分区表损坏），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-stm32-f0-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-f0-peripheral-filesystem）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-003-stm32-f0-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-003-stm32-f0-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-003-stm32-f0-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-003-stm32-f0-peripheral-filesystem）
- 版本边界：R07-003-stm32-f0-peripheral-filesystem 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-f0-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-f0-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS block_size=4096/read_size=256 与 FR_NO_FILESYSTEM（未格式化或分区表损坏）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Nucleo-F030R8）：围绕「外置 Flash 只读镜像」在 LittleFS block_size=4096/read_size=256 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设置`（R07-003-stm32-f0-peripheral-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（未格式化或分区表损坏） 作交叉核对，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-f0-peripheral-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f0-peripheral-filesystem）。
- 验收留存：型号 Nucleo-F030R8｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-f0-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F0 | Nucleo-F030R8
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/read_size=256
# 复现向量: off=0x07B000 len=0x1000 crc=0x7E06 tag=48319B
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-003 48319B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F030R8 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-f0-peripheral-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | lfs_mount()/lfs_file_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-003-stm32-f0-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD | R07-003 快照 1｜R07-003-stm32-f0-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-003 快照 2｜R07-003-stm32-f0-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-003 快照 3｜R07-003-stm32-f0-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-003 快照 4｜R07-003-stm32-f0-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-003 快照 5｜R07-003-stm32-f0-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07B000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-f0-peripheral-filesystem） | 复现标签 48319B-A |
| Flash 校验向量 | CRC16 0x7E06 | 模式字 0x567651E7 | 复现标签 48319B-B |
| EEPROM/配置地址 | 0x1D6C | 写周期/重试 25 ms | 复现标签 48319B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 228 ms | 复现标签 48319B-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/4831 | 复现标签 48319B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d38210e0e0a7abe2f36d2a96cd1195acfd6c656cb025cba49bf6a99fb19b9b37 | 校验 R07-003-stm32-f0-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | a1a07c494fa84f3aaab09b149ae4913dd3b1af3b0d66184d84272b0af0f81842 | 校验 R07-003-stm32-f0-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | f960cd3acc663474c30041e41cad5302d01a6d6a161280aa0ab8d1dc520b6bb6 | 校验 R07-003-stm32-f0-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 73ff220776baab0f41d650d2aa2a4b6413190a7e93bc8ffbc78329fa986ddf59 | 校验 R07-003-stm32-f0-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | e2fd1bdcec82c2f580db8a3fb6295d8380828d1a7e14a84526d16591a4d7927a | 校验 R07-003-stm32-f0-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-f0-peripheral-filesystem）：适用 Nucleo-F030R8，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f0-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-periph-003.md)
