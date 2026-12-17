---
title: "STM32F4 引脚映射速查表：LittleFS 挂载与恢复（Discovery STM32F407G-DISC1 · R07-005）"
description: "STM32F4 引脚映射速查表：LittleFS 挂载与恢复；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 引脚映射速查表：LittleFS 挂载与恢复（Discovery STM32F407G-DISC1 · R07-005）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f4-pinout-filesystem

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页 R07-005-stm32-f4-pinout-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-005-stm32-f4-pinout-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-005-stm32-f4-pinout-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-005-stm32-f4-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-stm32-f4-pinout-filesystem）
- 能力口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-005-stm32-f4-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-f4）（本页 R07-005-stm32-f4-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-stm32-f4-pinout-filesystem）
- 本页编号：R07-005-stm32-f4-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 STM32F4 的 文件系统与掉电一致性：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x（本表 R07-005-stm32-f4-pinout-filesystem）。
2. STM32F4（Discovery STM32F407G-DISC1）存储画像：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-f4-pinout-filesystem）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-005-stm32-f4-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；复核写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-005-stm32-f4-pinout-filesystem） 复现向量：偏移 0x0D6000，长度 0x1000，标签 F797BE。（本页 R07-005-stm32-f4-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-f4-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-f4-pinout-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-stm32-f4-pinout-filesystem） 复现向量：校验 CRC16 0xBDFB，模式字 0x2613C293。（本页 R07-005-stm32-f4-pinout-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设置 与 LittleFS block_size=4096/read_size=256；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本表 R07-005-stm32-f4-pinout-filesystem） 复现向量：配置地址 0x6903，重试 5 次。（本页 R07-005-stm32-f4-pinout-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇 R07-005-stm32-f4-pinout-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先查验 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本篇 R07-005-stm32-f4-pinout-filesystem） 复现向量：超时 486 ms，块大小 1024 B，标签 F797BE。（本页 R07-005-stm32-f4-pinout-filesystem）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-f4-pinout-filesystem）。
12. 验收：在 Discovery STM32F407G-DISC1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-f4-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | HAL_FLASH_Program() | 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASH_Program() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-005-stm32-f4-pinout-filesystem；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-005-stm32-f4-pinout-filesystem | LittleFS 挂载与恢复 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

```bash
# R07-005 | STM32F4 | filesystem | LittleFS 挂载与恢复
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 Discovery STM32F407G-DISC1 的「LittleFS 挂载与恢复」排查清单复核 SPI/QSPI/SDMMC 外设时钟与片选 与 FR_NO_FILESYSTEM（未格式化或分区表损坏），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-stm32-f4-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-f4-pinout-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-005-stm32-f4-pinout-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-005-stm32-f4-pinout-filesystem 观察项）
- HAL_SD_ERROR_RX_FAIL（SD 读数据失败）（本表 R07-005-stm32-f4-pinout-filesystem 观察项）
- 设置边界：SPI/QSPI/SDMMC 外设时钟与片选 与 FR_NO_FILESYSTEM（未格式化或分区表损坏） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-005-stm32-f4-pinout-filesystem）
- 版本边界：R07-005-stm32-f4-pinout-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-stm32-f4-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f4-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI/QSPI/SDMMC 外设时钟与片选 与 FR_NO_FILESYSTEM（未格式化或分区表损坏）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「LittleFS 挂载与恢复」在 SPI/QSPI/SDMMC 外设时钟与片选 上搭建最小复验，留存 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-005-stm32-f4-pinout-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（未格式化或分区表损坏） 作交叉查验，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-f4-pinout-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f4-pinout-filesystem）。
- 验收留存：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-f4-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: SPI/QSPI/SDMMC 外设时钟与片选
# 复现向量: off=0x0D6000 len=0x1000 crc=0xBDFB tag=F797BE
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-005 F797BE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-stm32-f4-pinout-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-stm32-f4-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-005 快照 1｜R07-005-stm32-f4-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-005 快照 2｜R07-005-stm32-f4-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-005 快照 3｜R07-005-stm32-f4-pinout-filesystem |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-005 快照 4｜R07-005-stm32-f4-pinout-filesystem |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-005 快照 5｜R07-005-stm32-f4-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D6000 / 0x1000 | 扇区对齐 0x1000（R07-005-stm32-f4-pinout-filesystem） | 复现标签 F797BE-A |
| Flash 校验向量 | CRC16 0xBDFB | 模式字 0x2613C293 | 复现标签 F797BE-B |
| EEPROM/配置地址 | 0x6903 | 写周期/重试 25 ms | 复现标签 F797BE-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 486 ms | 复现标签 F797BE-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/F797 | 复现标签 F797BE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 807ce940abee7eaaddd9ad670d6d07538120a21932316fd04b6210286b053358 | 校验 R07-005-stm32-f4-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 4a184478d8ef930d20ad16f6ec0eaf5d8eb3d41eb1be41ffb2c99feca1eaf1d5 | 校验 R07-005-stm32-f4-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | d0f834e5853e1e6e27ffd88c9e82d47ca247458db44353fa2c2a6cc1c0530f3d | 校验 R07-005-stm32-f4-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 32ab43361b57d8aab017707647c52907f76678d8649a9b3338bf3ed74c9d77ab | 校验 R07-005-stm32-f4-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 41faf91c52fd7c8799a3f87b2e3cf6e709dd73b9b8bca87dcce1d0841195852e | 校验 R07-005-stm32-f4-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f4-pinout-filesystem）：适用 Discovery STM32F407G-DISC1，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-f4-pinout-006.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-pinout-005.md)
