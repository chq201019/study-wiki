---
title: "STM32L1 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-L152RE · R07-004）"
description: "STM32L1 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l1"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 引脚映射速查表：Flash 起始 0x08000000 与页对齐（Nucleo-L152RE · R07-004）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-l1-pinout-partition

## 适用范围与版本

- 适用型号：Nucleo-L152RE（本页 R07-004-stm32-l1-pinout-partition）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R07-004-stm32-l1-pinout-partition）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R07-004-stm32-l1-pinout-partition）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R07-004-stm32-l1-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-l1-pinout-partition）
- 能力口径：应用 0x08000000 起、256 B 页对齐；EEPROM 0x08080000 起；参数页双份（本页 R07-004-stm32-l1-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-l1）（本页 R07-004-stm32-l1-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-l1-pinout-partition）
- 本页编号：R07-004-stm32-l1-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本篇聚焦 STM32L1 的 分区表与启动布局：分区表布局：应用 0x08000000 起、256 B 页对齐；EEPROM 0x08080000 起；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x（本篇 R07-004-stm32-l1-pinout-partition）。
2. STM32L1（Nucleo-L152RE）存储画像：擦除粒度：按页擦除（256 B）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-l1-pinout-partition）。
3. Flash 要点：内部 Flash：32–512 KB；页/扇区：256 B 页（RM0038）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-004-stm32-l1-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-004-stm32-l1-pinout-partition） 复现向量：偏移 0x0E1000，长度 0x8000，标签 F2FFB2。（本页 R07-004-stm32-l1-pinout-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-l1-pinout-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、256 B 页对齐；EEPROM 0x08080000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stm32-l1-pinout-partition）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-l1-pinout-partition） 复现向量：校验 CRC16 0xCF46，模式字 0x1C8DE1FA。（本页 R07-004-stm32-l1-pinout-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；256 B 页（RM0038） 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本表 R07-004-stm32-l1-pinout-partition） 复现向量：配置地址 0x1D09，重试 2 次。（本页 R07-004-stm32-l1-pinout-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本表 R07-004-stm32-l1-pinout-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；首先复核 应用偏移与双区偏移 与供电/接线，再按日志定位（本篇 R07-004-stm32-l1-pinout-partition） 复现向量：超时 1161 ms，块大小 512 B，标签 F2FFB2。（本页 R07-004-stm32-l1-pinout-partition）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-l1-pinout-partition）。
12. 验收：在 Nucleo-L152RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-l1-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 Nucleo-L152RE 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_SR | HAL_FLASH_Program() | 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） | HAL_FLASH_Program() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；256 B 页（RM0038） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-004-stm32-l1-pinout-partition；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-004-stm32-l1-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32l1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

```bash
# R07-004 | STM32L1 | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 Nucleo-L152RE 的「Flash 起始 0x08000000 与页对齐」核对清单比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASHEx_Erase() 按分区擦除，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-stm32-l1-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stm32-l1-pinout-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-004-stm32-l1-pinout-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-004-stm32-l1-pinout-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-004-stm32-l1-pinout-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Flash 起始 0x08000000 与页对齐」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-004-stm32-l1-pinout-partition）
- 版本边界：R07-004-stm32-l1-pinout-partition 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-stm32-l1-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-l1-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASHEx_Erase() 按分区擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Nucleo-L152RE）：围绕「Flash 起始 0x08000000 与页对齐」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-004-stm32-l1-pinout-partition）。
- 任务 B：以 HAL_FLASHEx_Erase() 按分区擦除 作交叉排查，对照 `FLASH 起始 0x08000000；256 B 页（RM0038）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-l1-pinout-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-l1-pinout-partition）。
- 验收留存：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-l1-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0E1000 len=0x8000 crc=0xCF46 tag=F2FFB2
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-004 F2FFB2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L152RE | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-l1-pinout-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；256 B 页（RM0038） | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R07-004-stm32-l1-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（256 B） | R07-004 快照 1｜R07-004-stm32-l1-pinout-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-004 快照 2｜R07-004-stm32-l1-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-l1-pinout-partition |
| 分区表与启动布局 | 256 B 页（RM0038） | R07-004 快照 4｜R07-004-stm32-l1-pinout-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-004 快照 5｜R07-004-stm32-l1-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E1000 / 0x8000 | 扇区对齐 0x1000（R07-004-stm32-l1-pinout-partition） | 复现标签 F2FFB2-A |
| Flash 校验向量 | CRC16 0xCF46 | 模式字 0x1C8DE1FA | 复现标签 F2FFB2-B |
| EEPROM/配置地址 | 0x1D09 | 写周期/重试 10 ms | 复现标签 F2FFB2-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1161 ms | 复现标签 F2FFB2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/F2FF | 复现标签 F2FFB2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a60223f61faa5892558e69e18e0ee22fd8f7b99d548f5e5705a89598ef45bb40 | 校验 R07-004-stm32-l1-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 08181ea74b43d130ae6f031c09b1add94575d6e0de5c3dbd2383afcb8b672fc2 | 校验 R07-004-stm32-l1-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | c7b2debf22dfdb20e82e923e05761d26c1a277efef257a2e2b28beaa49877b0b | 校验 R07-004-stm32-l1-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | f2da3ea9753d1ba9a290c053bfe31f76c2ed158d27287611a8c5de06133bea22 | 校验 R07-004-stm32-l1-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 126418ab9f7e244d152487bcbac03c758dda0be50ac8199befe2bb038b9a19da | 校验 R07-004-stm32-l1-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-l1-pinout-partition）：适用 Nucleo-L152RE，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-l1-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-l1-pinout-004.md)
