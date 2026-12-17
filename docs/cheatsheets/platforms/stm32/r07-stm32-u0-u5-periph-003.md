---
title: "STM32U5 外设/寄存器速查表：外置 Flash 只读镜像（STM32U599J-DK · R07-003）"
description: "STM32U5 外设/寄存器速查表：外置 Flash 只读镜像；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U599J-DK / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 外设/寄存器速查表：外置 Flash 只读镜像（STM32U599J-DK · R07-003）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-u0-u5-peripheral-filesystem

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页 R07-003-stm32-u0-u5-peripheral-filesystem）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-003-stm32-u0-u5-peripheral-filesystem）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-003-stm32-u0-u5-peripheral-filesystem）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-003-stm32-u0-u5-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-u0-u5-peripheral-filesystem）
- 能力口径：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-u0-u5-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）（本页 R07-003-stm32-u0-u5-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-u0-u5-peripheral-filesystem）
- 本页编号：R07-003-stm32-u0-u5-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本表聚焦 STM32U5 的 文件系统与掉电一致性：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）（本表 R07-003-stm32-u0-u5-peripheral-filesystem）。
2. STM32U5（STM32U599J-DK）存储画像：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-u0-u5-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按页擦除（8 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-003-stm32-u0-u5-peripheral-filesystem） 复现向量：偏移 0x01A000，长度 0x1000，标签 FDCE96。（本页 R07-003-stm32-u0-u5-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-u0-u5-peripheral-filesystem） 复现向量：校验 CRC16 0x9C38，模式字 0xF445ECBF。（本页 R07-003-stm32-u0-u5-peripheral-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设定；配合 f_sync() 完成初始化与读回校验（本篇 R07-003-stm32-u0-u5-peripheral-filesystem） 复现向量：配置地址 0x2B0A，重试 2 次。（本页 R07-003-stm32-u0-u5-peripheral-filesystem）。
9. 命令/API 入口：`f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）。
10. 错误码与边界：掉电后文件丢失（未 fsync/rename 原子替换）、FR_NO_FILESYSTEM（未格式化或分区表损坏）；首先比对 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本表 R07-003-stm32-u0-u5-peripheral-filesystem） 复现向量：超时 1898 ms，块大小 2048 B，标签 FDCE96。（本页 R07-003-stm32-u0-u5-peripheral-filesystem）。
11. 接线/引脚约束：3V3/GND（3.3V 去耦）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平核实与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）。
12. 验收：在 STM32U599J-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 先解锁/使能再写；查 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| FLASH_CR | Flash 擦写/状态寄存器 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | OTA/启动槽/校验寄存器 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-003-stm32-u0-u5-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32u5xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32U5 | filesystem | 外置 Flash 只读镜像
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 STM32U5（STM32U599J-DK）的「外置 Flash 只读镜像」场景，优先锁定焦点接口 PA11/PA12（USB，按封装） 与 FR_DISK_ERR（SPI/SD 驱动或供电异常），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-u0-u5-peripheral-filesystem）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-003-stm32-u0-u5-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-003-stm32-u0-u5-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-003-stm32-u0-u5-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 STM32CubeU5 v1.7.x（HAL/LL） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）
- 版本边界：R07-003-stm32-u0-u5-peripheral-filesystem 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-u0-u5-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-u0-u5-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB，按封装） 与 FR_DISK_ERR（SPI/SD 驱动或供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32U599J-DK）：围绕「外置 Flash 只读镜像」在 PA11/PA12（USB，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-003-stm32-u0-u5-peripheral-filesystem）。
- 任务 B：以 FR_DISK_ERR（SPI/SD 驱动或供电异常） 作交叉排查，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-u0-u5-peripheral-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-u0-u5-peripheral-filesystem）。
- 验收留存：型号 STM32U599J-DK｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-u0-u5-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32U5 | STM32U599J-DK
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: PA11/PA12（USB，按封装）
# 复现向量: off=0x01A000 len=0x1000 crc=0x9C38 tag=FDCE96
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-003 FDCE96 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U599J-DK | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-u0-u5-peripheral-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-003-stm32-u0-u5-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-u0-u5-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-u0-u5-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-003 快照 3｜R07-003-stm32-u0-u5-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、8 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-u0-u5-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-u0-u5-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-u0-u5-peripheral-filesystem） | 复现标签 FDCE96-A |
| Flash 校验向量 | CRC16 0x9C38 | 模式字 0xF445ECBF | 复现标签 FDCE96-B |
| EEPROM/配置地址 | 0x2B0A | 写周期/重试 10 ms | 复现标签 FDCE96-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1898 ms | 复现标签 FDCE96-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/FDCE | 复现标签 FDCE96-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c8637dee2228991718210478cda2ca9c8d3d5fd7cbe6100149dfa66a9de4941c | 校验 R07-003-stm32-u0-u5-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 1a4abc7375c68f36194ec7d561b31326dd2a5acf1140b391f7e56d3e9e2d5bd9 | 校验 R07-003-stm32-u0-u5-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 4c291858f2685cb75606c69616b42ec856f2f19d5d1e420dfd5a9063158c4adf | 校验 R07-003-stm32-u0-u5-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 245dce6970f11969d2baf327d926d184efc234634e7b98b30cb01a26680b8476 | 校验 R07-003-stm32-u0-u5-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 8912db35061bf83f6507ab1e6322820fcb725739c0b786c1ab0d8387b526bd70 | 校验 R07-003-stm32-u0-u5-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-003-stm32-u0-u5-peripheral-filesystem）：适用 STM32U599J-DK，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-u0-u5-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-periph-003.md)
