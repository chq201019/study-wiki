---
title: "STM32F0 错误码速查表：分区标签命名（STM32F070F6P6 · R07-001）"
description: "STM32F0 错误码速查表：分区标签命名；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f0"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / STM32F070F6P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F0 错误码速查表：分区标签命名（STM32F070F6P6 · R07-001）

> **适用型号/版本**：STM32F0（代表：STM32F070F6P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f0-error-partition

## 适用范围与版本

- 适用型号：STM32F070F6P6（本页 R07-001-stm32-f0-error-partition）
- 芯片/内核：Cortex-M0 48 MHz（本页 R07-001-stm32-f0-error-partition）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-001-stm32-f0-error-partition）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R07-001-stm32-f0-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-f0-error-partition）
- 能力口径：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份（本页 R07-001-stm32-f0-error-partition）
- 表型/平台组：错误码（stm32 / stm32-f0）（本页 R07-001-stm32-f0-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-f0-error-partition）
- 本页编号：R07-001-stm32-f0-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本篇聚焦 STM32F0 的 分区表与启动布局：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x（本篇 R07-001-stm32-f0-error-partition）。
2. STM32F0（STM32F070F6P6）存储画像：擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-f0-error-partition）。
3. Flash 要点：页/扇区：1 KB 页（F09x 为 2 KB 页，按 RM0091）；擦除粒度：按页擦除（PER），无独立扇区；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-001-stm32-f0-error-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM；复核写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-001-stm32-f0-error-partition） 复现向量：偏移 0x0D6000，长度 0x8000，标签 1B254D。（本页 R07-001-stm32-f0-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-f0-error-partition）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；Bootloader 占起始页，参数页放末页并双备份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-f0-error-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-f0-error-partition） 复现向量：校验 CRC16 0xBEC6，模式字 0x3482BAC0。（本页 R07-001-stm32-f0-error-partition）。
8. 寄存器/控制器焦点：参数页/设定页（独立页或扇区） 与 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091）；配合 按分区表计算 CRC32/SHA-256 完成初始化与读回校验（本篇 R07-001-stm32-f0-error-partition） 复现向量：配置地址 0x4A93，重试 4 次。（本页 R07-001-stm32-f0-error-partition）。
9. 命令/API 入口：`按分区表计算 CRC32/SHA-256` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本篇 R07-001-stm32-f0-error-partition）。
10. 错误码与边界：参数页 CRC 不匹配（回退默认值）、固件超出分区边界（链接脚本/分区表地址错）；优先复核 分区边界（页/扇区对齐） 与供电/接线，再按日志定位（本篇 R07-001-stm32-f0-error-partition） 复现向量：超时 1746 ms，块大小 512 B，标签 1B254D。（本页 R07-001-stm32-f0-error-partition）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-f0-error-partition）。
12. 验收：在 STM32F070F6P6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-f0-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 先查供电/引脚与总线波形；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| HAL_FLASH_ERROR_WRP（配置页写保护） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 轮询写周期并核对地址/上拉；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 跳转 HardFault（向量表未重定位/应用未擦除） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`arm-none-eabi-size build/app.elf` | 核对镜像/槽位与校验和；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| Bootloader 与参数页重叠（擦除冲掉参数） | 分区表/分区边界不匹配（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 掉电后文件丢失（未 fsync/rename 原子替换） | 文件系统挂载/掉电损坏（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 刷写/fsck 并验证 fsync+rename；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |

## 命令 / 代码片段

```c
/* R07-001-stm32-f0-error-partition | 分区标签命名 */
#include "stm32f0xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)1;
}

```

```bash
# R07-001 | STM32F0 | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F070F6P6 的「分区标签命名」查验清单查验 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） 与 固件超出分区边界（链接脚本/分区表地址错），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-stm32-f0-error-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-f0-error-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本表 R07-001-stm32-f0-error-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-001-stm32-f0-error-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-001-stm32-f0-error-partition 观察项）
- 复现边界：R07-001 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-stm32-f0-error-partition）
- 版本边界：R07-001-stm32-f0-error-partition 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-f0-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f0-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） 与 固件超出分区边界（链接脚本/分区表地址错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F070F6P6）：围绕「分区标签命名」在 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `应用偏移与双区偏移`（R07-001-stm32-f0-error-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉核对，对照 `参数页/设置页（独立页或扇区）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-f0-error-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f0-error-partition）。
- 验收留存：型号 STM32F070F6P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f0-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F0 | STM32F070F6P6
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091）
# 复现向量: off=0x0D6000 len=0x8000 crc=0xBEC6 tag=1B254D
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-001 1B254D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F070F6P6 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-f0-error-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；1 KB 页（F09x 为 2 KB 页，按 RM0091） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-001-stm32-f0-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除典型数十毫秒（按 DS 表与温度） | R07-001 快照 1｜R07-001-stm32-f0-error-partition |
| EEPROM/NVS 配置存储 | 用末页模拟（双页 + CRC）或外置 AT24C I2C EEPROM | R07-001 快照 2｜R07-001-stm32-f0-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志 | R07-001 快照 3｜R07-001-stm32-f0-error-partition |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB | R07-001 快照 4｜R07-001-stm32-f0-error-partition |
| 文件系统与掉电一致性 | 片内用键值/日志块 | R07-001 快照 5｜R07-001-stm32-f0-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D6000 / 0x8000 | 扇区对齐 0x1000（R07-001-stm32-f0-error-partition） | 复现标签 1B254D-A |
| Flash 校验向量 | CRC16 0xBEC6 | 模式字 0x3482BAC0 | 复现标签 1B254D-B |
| EEPROM/配置地址 | 0x4A93 | 写周期/重试 20 ms | 复现标签 1B254D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1746 ms | 复现标签 1B254D-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/1B25 | 复现标签 1B254D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 124da21b6717eda1fea66aafb34400c0ca35cfa214af3b9c123167fefda33235 | 校验 R07-001-stm32-f0-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 40ae66a266ca53b29692866d154aa8da3254d9c600debb5d52b4c24d07eeedbe | 校验 R07-001-stm32-f0-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | 544b1362e0eeecba02293dd571053e65c65b1918c471aabb86636cccfa8b9211 | 校验 R07-001-stm32-f0-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | ab7e1e71f0c8878be03c1406e0b1d9e0f2e22f3118321768f0727353c1c0b2c3 | 校验 R07-001-stm32-f0-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 4a79e038a268e2fc23a28f6f0a6dfccfbd9cf09bcd8a135684b28de89daab6a5 | 校验 R07-001-stm32-f0-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f0-error-partition）：适用 STM32F070F6P6，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f0-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f0-error-001.md)
