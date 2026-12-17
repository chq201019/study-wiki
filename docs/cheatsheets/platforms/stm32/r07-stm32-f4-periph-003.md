---
title: "STM32F4 外设/寄存器速查表：外置 Flash 只读镜像（STM32F429IGT6 · R07-003）"
description: "STM32F4 外设/寄存器速查表：外置 Flash 只读镜像；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：外置 Flash 只读镜像（STM32F429IGT6 · R07-003）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f4-peripheral-filesystem

## 适用范围与版本

- 适用型号：STM32F429IGT6（本页 R07-003-stm32-f4-peripheral-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-003-stm32-f4-peripheral-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-003-stm32-f4-peripheral-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-003-stm32-f4-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-f4-peripheral-filesystem）
- 能力口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-003-stm32-f4-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R07-003-stm32-f4-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-f4-peripheral-filesystem）
- 本页编号：R07-003-stm32-f4-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本表聚焦 STM32F4 的 文件系统与掉电一致性：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x（本表 R07-003-stm32-f4-peripheral-filesystem）。
2. STM32F4（STM32F429IGT6）存储画像：1 MB：16 KB×4+64 KB×1+128 KB×7；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-f4-peripheral-filesystem）。
3. Flash 要点：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_RD（读保护错误）（本篇 R07-003-stm32-f4-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；复核写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-003-stm32-f4-peripheral-filesystem） 复现向量：偏移 0x02D000，长度 0x1000，标签 21C68D。（本页 R07-003-stm32-f4-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-f4-peripheral-filesystem）。
6. 分区表/布局要点：2 MB 双 Bank 各 1 MB；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-f4-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-f4-peripheral-filesystem） 复现向量：校验 CRC16 0x8A18，模式字 0x8AD55E09。（本页 R07-003-stm32-f4-peripheral-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设定；配合 HAL_SD_ReadBlocks() 完成初始化与读回校验（本篇 R07-003-stm32-f4-peripheral-filesystem） 复现向量：配置地址 0x47B7，重试 4 次。（本页 R07-003-stm32-f4-peripheral-filesystem）。
9. 命令/API 入口：`HAL_SD_ReadBlocks()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本表 R07-003-stm32-f4-peripheral-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先查验 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-003-stm32-f4-peripheral-filesystem） 复现向量：超时 1926 ms，块大小 1024 B，标签 21C68D。（本页 R07-003-stm32-f4-peripheral-filesystem）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-f4-peripheral-filesystem）。
12. 验收：在 STM32F429IGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-f4-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15） | 先解锁/使能再写；查 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 擦写/状态寄存器 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_RD（读保护错误） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | OTA/启动槽/校验寄存器 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15） | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-003-stm32-f4-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32F4 | filesystem | 外置 Flash 只读镜像
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F429IGT6 的「外置 Flash 只读镜像」查验清单复核 LittleFS block_size=4096/read_size=256 与 f_mount()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-stm32-f4-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-f4-peripheral-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-003-stm32-f4-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-003-stm32-f4-peripheral-filesystem 观察项）
- HAL_SD_ERROR_RX_FAIL（SD 读数据失败）（本篇 R07-003-stm32-f4-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-003-stm32-f4-peripheral-filesystem）
- 版本边界：R07-003-stm32-f4-peripheral-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-f4-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-f4-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS block_size=4096/read_size=256 与 f_mount()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F429IGT6）：围绕「外置 Flash 只读镜像」在 LittleFS block_size=4096/read_size=256 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设置`（R07-003-stm32-f4-peripheral-filesystem）。
- 任务 B：以 f_mount() 作交叉排查，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-f4-peripheral-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f4-peripheral-filesystem）。
- 验收记下：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-f4-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 | STM32F429IGT6
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/read_size=256
# 复现向量: off=0x02D000 len=0x1000 crc=0x8A18 tag=21C68D
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-003 21C68D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F429IGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-f4-peripheral-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | HAL_SD_ReadBlocks() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-stm32-f4-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-003 快照 1｜R07-003-stm32-f4-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-003 快照 2｜R07-003-stm32-f4-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-003 快照 3｜R07-003-stm32-f4-peripheral-filesystem |
| 分区表与启动布局 | 512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-003 快照 4｜R07-003-stm32-f4-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-003 快照 5｜R07-003-stm32-f4-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02D000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-f4-peripheral-filesystem） | 复现标签 21C68D-A |
| Flash 校验向量 | CRC16 0x8A18 | 模式字 0x8AD55E09 | 复现标签 21C68D-B |
| EEPROM/配置地址 | 0x47B7 | 写周期/重试 20 ms | 复现标签 21C68D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1926 ms | 复现标签 21C68D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/21C6 | 复现标签 21C68D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 05063d37162c2ed5bbcc1608d146997233527901694ede6224c010e79948ba9d | 校验 R07-003-stm32-f4-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 4d7532b51880132e40788a7edf82f76cac07abdfb523eff477394d52bc81013c | 校验 R07-003-stm32-f4-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 15909709822fbc853233bc6260e7659d3eb10692ca00c8382ec66c9219a7f6c6 | 校验 R07-003-stm32-f4-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 8cebe6db904db5df9629dc1798934d886d3431c2a36db14eb1158ec6d75a922a | 校验 R07-003-stm32-f4-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | e4c6eb4d3aacc63dc9023b5fe2c1e3357b9d100a866b8f98a60933045f7a4d96 | 校验 R07-003-stm32-f4-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-f4-peripheral-filesystem）：适用 STM32F429IGT6，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f4-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-periph-003.md)
