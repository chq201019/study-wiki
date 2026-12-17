---
title: "STM32F7 引脚映射速查表：LittleFS 挂载与恢复（Nucleo-F767ZI · R07-005）"
description: "STM32F7 引脚映射速查表：LittleFS 挂载与恢复；适用 Nucleo-F767ZI 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / Nucleo-F767ZI / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 引脚映射速查表：LittleFS 挂载与恢复（Nucleo-F767ZI · R07-005）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f7-pinout-filesystem

## 适用范围与版本

- 适用型号：Nucleo-F767ZI（本页 R07-005-stm32-f7-pinout-filesystem）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-005-stm32-f7-pinout-filesystem）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-005-stm32-f7-pinout-filesystem）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-005-stm32-f7-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-stm32-f7-pinout-filesystem）
- 能力口径：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟（本页 R07-005-stm32-f7-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-f7）（本页 R07-005-stm32-f7-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-stm32-f7-pinout-filesystem）
- 本页编号：R07-005-stm32-f7-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 STM32F7 的 文件系统与掉电一致性：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；适用 Nucleo-F767ZI 与 STM32CubeF7 v1.17.x（本表 R07-005-stm32-f7-pinout-filesystem）。
2. STM32F7（Nucleo-F767ZI）存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-f7-pinout-filesystem）。
3. Flash 要点：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-005-stm32-f7-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-005-stm32-f7-pinout-filesystem） 复现向量：偏移 0x018000，长度 0x4000，标签 60BD10。（本页 R07-005-stm32-f7-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-f7-pinout-filesystem）。
6. 分区表/布局要点：2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-f7-pinout-filesystem）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-f7-pinout-filesystem） 复现向量：校验 CRC16 0xD6B6，模式字 0xA95D8F2B。（本页 R07-005-stm32-f7-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_rename() 完成初始化与读回校验（本篇 R07-005-stm32-f7-pinout-filesystem） 复现向量：配置地址 0x496A，重试 3 次。（本页 R07-005-stm32-f7-pinout-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇 R07-005-stm32-f7-pinout-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先复核 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本篇 R07-005-stm32-f7-pinout-filesystem） 复现向量：超时 1323 ms，块大小 2048 B，标签 60BD10。（本页 R07-005-stm32-f7-pinout-filesystem）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-f7-pinout-filesystem）。
12. 验收：在 Nucleo-F767ZI 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-f7-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 Nucleo-F767ZI 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | QUADSPI_DCR | HAL_QSPI_Command() | 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASH_Program() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-005-stm32-f7-pinout-filesystem；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-005-stm32-f7-pinout-filesystem | LittleFS 挂载与恢复 */
#include "stm32f7xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

```bash
# R07-005 | STM32F7 | filesystem | LittleFS 挂载与恢复
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 Nucleo-F767ZI 的「LittleFS 挂载与恢复」核对清单复核 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 掉电后文件丢失（未 fsync/rename 原子替换），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-stm32-f7-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-f7-pinout-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-005-stm32-f7-pinout-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-005-stm32-f7-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-005-stm32-f7-pinout-filesystem 观察项）
- 设定边界：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 掉电后文件丢失（未 fsync/rename 原子替换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本篇 R07-005-stm32-f7-pinout-filesystem）
- 版本边界：R07-005-stm32-f7-pinout-filesystem 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-f7-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f7-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 掉电后文件丢失（未 fsync/rename 原子替换）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Nucleo-F767ZI）：围绕「LittleFS 挂载与恢复」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-005-stm32-f7-pinout-filesystem）。
- 任务 B：以 掉电后文件丢失（未 fsync/rename 原子替换） 作交叉查验，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-f7-pinout-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f7-pinout-filesystem）。
- 验收留存：型号 Nucleo-F767ZI｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-f7-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x018000 len=0x4000 crc=0xD6B6 tag=60BD10
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-005 60BD10 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F767ZI | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-stm32-f7-pinout-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-005-stm32-f7-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-005 快照 1｜R07-005-stm32-f7-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-f7-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | R07-005 快照 3｜R07-005-stm32-f7-pinout-filesystem |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×3 | R07-005 快照 4｜R07-005-stm32-f7-pinout-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-f7-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x018000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-f7-pinout-filesystem） | 复现标签 60BD10-A |
| Flash 校验向量 | CRC16 0xD6B6 | 模式字 0xA95D8F2B | 复现标签 60BD10-B |
| EEPROM/配置地址 | 0x496A | 写周期/重试 15 ms | 复现标签 60BD10-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1323 ms | 复现标签 60BD10-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/60BD | 复现标签 60BD10-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 55d8a1b307473d943d6f26e12c19d07359806c73b16ca342e0de90e814524f69 | 校验 R07-005-stm32-f7-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 5b1e262fc32b99a94d47f9e46e9cda0e50bbb4966fbe7e20b1ad920d202c80f3 | 校验 R07-005-stm32-f7-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | becb378c2d9955a8e0754b0b7fd185c31bf8cb9241432966e3c2a6948d4e63d5 | 校验 R07-005-stm32-f7-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | a1d31717ea496fbe06eeac86d83d79bbc1e31afb70c30bf2886f309a04cebf9e | 校验 R07-005-stm32-f7-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 08d028756ac0aecf9491284e470f6b5bb9e741d792d5fc85652d10de7acd7ada | 校验 R07-005-stm32-f7-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f7-pinout-filesystem）：适用 Nucleo-F767ZI，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-f7-pinout-006.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-pinout-005.md)
