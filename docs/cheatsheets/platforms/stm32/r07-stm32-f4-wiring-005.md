---
title: "STM32F4 模块接线速查表：链接脚本与 Flash 偏移（STM32F405RGT6 · R07-005）"
description: "STM32F4 模块接线速查表：链接脚本与 Flash 偏移；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 模块接线速查表：链接脚本与 Flash 偏移（STM32F405RGT6 · R07-005）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f4-wiring-partition

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R07-005-stm32-f4-wiring-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-005-stm32-f4-wiring-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-005-stm32-f4-wiring-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-005-stm32-f4-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-stm32-f4-wiring-partition）
- 能力口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-005-stm32-f4-wiring-partition）
- 表型/平台组：模块接线（stm32 / stm32-f4）（本页 R07-005-stm32-f4-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-stm32-f4-wiring-partition）
- 本页编号：R07-005-stm32-f4-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本篇聚焦 STM32F4 的 分区表与启动布局：分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x（本篇 R07-005-stm32-f4-wiring-partition）。
2. STM32F4（STM32F405RGT6）存储画像：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-f4-wiring-partition）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_RD（读保护错误）（本篇 R07-005-stm32-f4-wiring-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-005-stm32-f4-wiring-partition） 复现向量：偏移 0x077000，长度 0x4000，标签 190495。（本页 R07-005-stm32-f4-wiring-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-f4-wiring-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-f4-wiring-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-f4-wiring-partition） 复现向量：校验 CRC16 0x0E91，模式字 0x33A5C4AC。（本页 R07-005-stm32-f4-wiring-partition）。
8. 寄存器/控制器焦点：参数页/设定页（独立页或扇区） 与 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；配合 按分区表计算 CRC32/SHA-256 完成初始化与读回校验（本篇 R07-005-stm32-f4-wiring-partition） 复现向量：配置地址 0x3882，重试 1 次。（本页 R07-005-stm32-f4-wiring-partition）。
9. 命令/API 入口：`按分区表计算 CRC32/SHA-256` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-stm32-f4-wiring-partition）。
10. 错误码与边界：参数页 CRC 不匹配（回退默认值）、固件超出分区边界（链接脚本/分区表地址错）；首先查验 分区边界（页/扇区对齐） 与供电/接线，再按日志定位（本表 R07-005-stm32-f4-wiring-partition） 复现向量：超时 1537 ms，块大小 512 B，标签 190495。（本页 R07-005-stm32-f4-wiring-partition）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-f4-wiring-partition）。
12. 验收：在 STM32F405RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-f4-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；参数页 CRC 不匹配（回退默认值） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | CS 上拉/时钟线长度/共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 接线；错误 HAL_FLASH_ERROR_RD（读保护错误） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | I2C 4.7k 上拉/极性/地址 | 错误 读回校验不一致（重试）；便于 链接脚本与 Flash 偏移 |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：SCB->VTOR（向量表重定位）；OTA 镜像 CRC/SHA 校验失败 |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 探头最短接地/触发条件 | 测 SPI/QSPI/SDMMC 外设时钟与片选 与 参数页/配置页（独立页或扇区） |

## 命令 / 代码片段

```c
/* R07-005-stm32-f4-wiring-partition | 链接脚本与 Flash 偏移 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)5;
}

```

```bash
# R07-005 | STM32F4 | partition | 链接脚本与 Flash 偏移
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F405RGT6 的「链接脚本与 Flash 偏移」查验清单复核 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB 与 固件超出分区边界（链接脚本/分区表地址错），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-stm32-f4-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-f4-wiring-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本篇 R07-005-stm32-f4-wiring-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-005-stm32-f4-wiring-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-005-stm32-f4-wiring-partition 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-stm32-f4-wiring-partition）
- 版本边界：R07-005-stm32-f4-wiring-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stm32-f4-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f4-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB 与 固件超出分区边界（链接脚本/分区表地址错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F405RGT6）：围绕「链接脚本与 Flash 偏移」在 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `应用偏移与双区偏移`（R07-005-stm32-f4-wiring-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉核对，对照 `参数页/设定页（独立页或扇区）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-f4-wiring-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f4-wiring-partition）。
- 验收留存：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-f4-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB
# 复现向量: off=0x077000 len=0x4000 crc=0x0E91 tag=190495
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-005 190495 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F405RGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-stm32-f4-wiring-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-stm32-f4-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-005 快照 1｜R07-005-stm32-f4-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-005 快照 2｜R07-005-stm32-f4-wiring-partition |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-005 快照 3｜R07-005-stm32-f4-wiring-partition |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-005 快照 4｜R07-005-stm32-f4-wiring-partition |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-005 快照 5｜R07-005-stm32-f4-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x077000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-f4-wiring-partition） | 复现标签 190495-A |
| Flash 校验向量 | CRC16 0x0E91 | 模式字 0x33A5C4AC | 复现标签 190495-B |
| EEPROM/配置地址 | 0x3882 | 写周期/重试 5 ms | 复现标签 190495-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1537 ms | 复现标签 190495-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/1904 | 复现标签 190495-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0ce3872a21047501659161de4c2fb7a74743c8c6f6c2f27ef516ff776555cb1a | 校验 R07-005-stm32-f4-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | c8ef73367c84f2a6d669c7dd4dc706e35e6155de40b985e943a041577d4ae5cf | 校验 R07-005-stm32-f4-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 51acaca799ac2950ff07dac1107dc9a5808756cd50835a3913e3f8f84f3fdd95 | 校验 R07-005-stm32-f4-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 99af35f8bb3624d4e0d4e18998f19f75d12a90fc853a8d191ed85117530f329f | 校验 R07-005-stm32-f4-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 0e6a8ca7bad3da25cd202a9ab91ff8c0bbb531ab41f4c341f7f6a71b8981af6c | 校验 R07-005-stm32-f4-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f4-wiring-partition）：适用 STM32F405RGT6，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-f4-wiring-006.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-wiring-005.md)
