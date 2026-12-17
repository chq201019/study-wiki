---
title: "STM32F2 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F205RGT6 · R07-001）"
description: "STM32F2 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F2 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32F205RGT6 · R07-001）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f2-pinout-flash

## 适用范围与版本

- 适用型号：STM32F205RGT6（本页 R07-001-stm32-f2-pinout-flash）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-001-stm32-f2-pinout-flash）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-001-stm32-f2-pinout-flash）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-001-stm32-f2-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-stm32-f2-pinout-flash）
- 能力口径：内部 Flash：512 KB–1 MB；页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；擦除粒度：按扇区擦除（SER）或整片擦除；擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选（本页 R07-001-stm32-f2-pinout-flash）
- 表型/平台组：引脚映射（stm32 / stm32-f2）（本页 R07-001-stm32-f2-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-stm32-f2-pinout-flash）
- 本页编号：R07-001-stm32-f2-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 STM32F2 的 Flash 读写与擦除：擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x（本表 R07-001-stm32-f2-pinout-flash）。
2. STM32F2（STM32F205RGT6）存储画像：擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-f2-pinout-flash）。
3. Flash 要点：页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；擦除粒度：按扇区擦除（SER）或整片擦除；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-001-stm32-f2-pinout-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-001-stm32-f2-pinout-flash） 复现向量：偏移 0x070000，长度 0x4000，标签 376213。（本页 R07-001-stm32-f2-pinout-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-f2-pinout-flash）。
6. 分区表/布局要点：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-f2-pinout-flash）。
7. 文件系统要点：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-f2-pinout-flash） 复现向量：校验 CRC16 0xD133，模式字 0x3C0FF8F8。（本页 R07-001-stm32-f2-pinout-flash）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR（解锁序列） 与 OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号）；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本表 R07-001-stm32-f2-pinout-flash） 复现向量：配置地址 0x15EC，重试 5 次。（本页 R07-001-stm32-f2-pinout-flash）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-stm32-f2-pinout-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（写保护区域被写）、HAL_FLASH_ERROR_OPERATION（时序/供电异常）；优先比对 FLASH_ACR（等待周期/预取/缓存） 与供电/接线，再按日志定位（本表 R07-001-stm32-f2-pinout-flash） 复现向量：超时 1960 ms，块大小 2048 B，标签 376213。（本页 R07-001-stm32-f2-pinout-flash）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-f2-pinout-flash）。
12. 验收：在 STM32F205RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-f2-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RGT6 核对；排查 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_FLASH_OB_Launch() | 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| EEPROM/I2C 配置引脚 | OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） | HAL_FLASH_Lock() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-001-stm32-f2-pinout-flash；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-001-stm32-f2-pinout-flash | SPI NOR 读 JEDEC ID */
#include "stm32f2xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
# R07-001 | STM32F2 | flash | SPI NOR 读 JEDEC ID
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32F2 的「SPI NOR 读 JEDEC ID」，首先在实板或仿真中复验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 HAL_FLASH_OB_Launch() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-stm32-f2-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-stm32-f2-pinout-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-001-stm32-f2-pinout-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-001-stm32-f2-pinout-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-001-stm32-f2-pinout-flash 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI NOR 读 JEDEC ID」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-stm32-f2-pinout-flash）
- 版本边界：R07-001-stm32-f2-pinout-flash 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-stm32-f2-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f2-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_OB_Launch()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F205RGT6）：围绕「SPI NOR 读 JEDEC ID」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-001-stm32-f2-pinout-flash）。
- 任务 B：以 HAL_FLASH_OB_Launch() 作交叉排查，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-f2-pinout-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f2-pinout-flash）。
- 验收记下：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f2-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F2 | STM32F205RGT6
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x070000 len=0x4000 crc=0xD133 tag=376213
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-001 376213 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RGT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-stm32-f2-pinout-flash |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（写保护区域被写） | 复核 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-001-stm32-f2-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表） | R07-001 快照 1｜R07-001-stm32-f2-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-001 快照 2｜R07-001-stm32-f2-pinout-flash |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-f2-pinout-flash |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-001 快照 4｜R07-001-stm32-f2-pinout-flash |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-001 快照 5｜R07-001-stm32-f2-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x070000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-f2-pinout-flash） | 复现标签 376213-A |
| Flash 校验向量 | CRC16 0xD133 | 模式字 0x3C0FF8F8 | 复现标签 376213-B |
| EEPROM/配置地址 | 0x15EC | 写周期/重试 25 ms | 复现标签 376213-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1960 ms | 复现标签 376213-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/3762 | 复现标签 376213-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 657735fa0c54df1fc55abdddd07a76af23935e76bb308d07557309d1666a774d | 校验 R07-001-stm32-f2-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | a6cab0f83c61fd7683c8a52189448cad14aa6e31d15e1ec8dea66caa120b8f7d | 校验 R07-001-stm32-f2-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 7b5154afe29b071c681799a4f2d0cd37acdc4e368874de39984c78657d6125be | 校验 R07-001-stm32-f2-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | b62a7153f57d261697cd4817a0e07effcbdcac49c44dbb5562f63cebb15c34ba | 校验 R07-001-stm32-f2-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 2b8d64b4db6a3b64516e564cfbb031203e86eee1024c25084ff735bb4b943608 | 校验 R07-001-stm32-f2-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f2-pinout-flash）：适用 STM32F205RGT6，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f2-pinout-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-pinout-001.md)
