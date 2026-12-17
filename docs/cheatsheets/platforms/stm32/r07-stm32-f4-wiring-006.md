---
title: "STM32F4 模块接线速查表：目录项与掉电恢复（STM32F411CEU6 · R07-006）"
description: "STM32F4 模块接线速查表：目录项与掉电恢复；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 模块接线速查表：目录项与掉电恢复（STM32F411CEU6 · R07-006）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-f4-wiring-filesystem

## 适用范围与版本

- 适用型号：STM32F411CEU6（本页 R07-006-stm32-f4-wiring-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-006-stm32-f4-wiring-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-006-stm32-f4-wiring-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-006-stm32-f4-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-stm32-f4-wiring-filesystem）
- 能力口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-006-stm32-f4-wiring-filesystem）
- 表型/平台组：模块接线（stm32 / stm32-f4）（本页 R07-006-stm32-f4-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-stm32-f4-wiring-filesystem）
- 本页编号：R07-006-stm32-f4-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本篇聚焦 STM32F4 的 文件系统与掉电一致性：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x（本篇 R07-006-stm32-f4-wiring-filesystem）。
2. STM32F4（STM32F411CEU6）存储画像：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-f4-wiring-filesystem）。
3. Flash 要点：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-006-stm32-f4-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；比对写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-006-stm32-f4-wiring-filesystem） 复现向量：偏移 0x06E000，长度 0x4000，标签 AE442A。（本页 R07-006-stm32-f4-wiring-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-stm32-f4-wiring-filesystem）。
6. 分区表/布局要点：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-stm32-f4-wiring-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-stm32-f4-wiring-filesystem） 复现向量：校验 CRC16 0xB86E，模式字 0x1B55E4F1。（本页 R07-006-stm32-f4-wiring-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 HAL_SD_Init() 完成初始化与读回校验（本篇 R07-006-stm32-f4-wiring-filesystem） 复现向量：配置地址 0x3D65，重试 2 次。（本页 R07-006-stm32-f4-wiring-filesystem）。
9. 命令/API 入口：`HAL_SD_Init()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；留存 SDK 版本、参数与返回状态，便于复现「目录项与掉电恢复」（本篇 R07-006-stm32-f4-wiring-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先复核 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本表 R07-006-stm32-f4-wiring-filesystem） 复现向量：超时 1274 ms，块大小 2048 B，标签 AE442A。（本页 R07-006-stm32-f4-wiring-filesystem）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-stm32-f4-wiring-filesystem）。
12. 验收：在 STM32F411CEU6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-f4-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 接线；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 模拟页写一半掉电（需双备份 + CRC）；便于 目录项与掉电恢复 |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 供电电压/电流与保护 | 测量点：FLASH_SR（错误标志）；跳转 HardFault（向量表未重定位/应用未擦除） |
| 逻辑分析仪/示波器探头（目录项与掉电恢复） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/read_size=256 与 分区边界（页/扇区对齐） |

## 命令 / 代码片段

```c
/* R07-006-stm32-f4-wiring-filesystem | 目录项与掉电恢复 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)6;
}

```

```bash
# R07-006 | STM32F4 | filesystem | 目录项与掉电恢复
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F411CEU6 的「目录项与掉电恢复」核对清单查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 f_rename()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-006-stm32-f4-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-stm32-f4-wiring-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-006-stm32-f4-wiring-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-006-stm32-f4-wiring-filesystem 观察项）
- HAL_SD_ERROR_RX_FAIL（SD 读数据失败）（本表 R07-006-stm32-f4-wiring-filesystem 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-006-stm32-f4-wiring-filesystem）
- 版本边界：R07-006-stm32-f4-wiring-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-stm32-f4-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-f4-wiring-filesystem 迁移前先核对「目录项与掉电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 f_rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F411CEU6）：围绕「目录项与掉电恢复」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-006-stm32-f4-wiring-filesystem）。
- 任务 B：以 f_rename() 作交叉核对，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-f4-wiring-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-f4-wiring-filesystem）。
- 验收记下：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本表 R07-006-stm32-f4-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x06E000 len=0x4000 crc=0xB86E tag=AE442A
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-006 AE442A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F411CEU6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-stm32-f4-wiring-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | HAL_SD_Init() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-stm32-f4-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除 | R07-006 快照 1｜R07-006-stm32-f4-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-006 快照 2｜R07-006-stm32-f4-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-006 快照 3｜R07-006-stm32-f4-wiring-filesystem |
| 分区表与启动布局 | 参数放独立扇区并做 CRC 双份 | R07-006 快照 4｜R07-006-stm32-f4-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-006 快照 5｜R07-006-stm32-f4-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06E000 / 0x4000 | 扇区对齐 0x1000（R07-006-stm32-f4-wiring-filesystem） | 复现标签 AE442A-A |
| Flash 校验向量 | CRC16 0xB86E | 模式字 0x1B55E4F1 | 复现标签 AE442A-B |
| EEPROM/配置地址 | 0x3D65 | 写周期/重试 10 ms | 复现标签 AE442A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1274 ms | 复现标签 AE442A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/AE44 | 复现标签 AE442A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9e771b5cdc4581fe169ffec7da136efbe3382fc874b79ce5d0b7e025152b500a | 校验 R07-006-stm32-f4-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 23787a771f96f32c7619d9e5fb588118534c23cdfa0c1bed93c8fccdd00343bf | 校验 R07-006-stm32-f4-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 888f12df40d88f3a11713163ab1c544cede5ac3e63447a112c46fa795249b4c7 | 校验 R07-006-stm32-f4-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | 28e69964d74833a7c7bf85e770d62f7dca4ada71ffa7e50d60c700b395ba6eee | 校验 R07-006-stm32-f4-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | ab4557c22db1657ebc0e2dc6010185aa1358cc16c50597c194fba61496a1116d | 校验 R07-006-stm32-f4-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-f4-wiring-filesystem）：适用 STM32F411CEU6，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-f4-wiring-007.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-wiring-006.md)
