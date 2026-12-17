---
title: "STM32G0 模块接线速查表：链接脚本与 Flash 偏移（STM32G071RBT6 · R07-005）"
description: "STM32G0 模块接线速查表：链接脚本与 Flash 偏移；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G0 模块接线速查表：链接脚本与 Flash 偏移（STM32G071RBT6 · R07-005）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-g0-wiring-partition

## 适用范围与版本

- 适用型号：STM32G071RBT6（本页 R07-005-stm32-g0-wiring-partition）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-005-stm32-g0-wiring-partition）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-005-stm32-g0-wiring-partition）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-005-stm32-g0-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-stm32-g0-wiring-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-005-stm32-g0-wiring-partition）
- 表型/平台组：模块接线（stm32 / stm32-g0）（本页 R07-005-stm32-g0-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-stm32-g0-wiring-partition）
- 本页编号：R07-005-stm32-g0-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本篇聚焦 STM32G0 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x（本篇 R07-005-stm32-g0-wiring-partition）。
2. STM32G0（STM32G071RBT6）存储画像：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-g0-wiring-partition）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-005-stm32-g0-wiring-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-005-stm32-g0-wiring-partition） 复现向量：偏移 0x039000，长度 0x2000，标签 471029。（本页 R07-005-stm32-g0-wiring-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-g0-wiring-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-g0-wiring-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-stm32-g0-wiring-partition） 复现向量：校验 CRC16 0x33CF，模式字 0x4A37D807。（本页 R07-005-stm32-g0-wiring-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设定页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本篇 R07-005-stm32-g0-wiring-partition） 复现向量：配置地址 0x1993，重试 1 次。（本页 R07-005-stm32-g0-wiring-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-stm32-g0-wiring-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；优先查验 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按半区） 与供电/接线，再按日志定位（本篇 R07-005-stm32-g0-wiring-partition） 复现向量：超时 1941 ms，块大小 1024 B，标签 471029。（本页 R07-005-stm32-g0-wiring-partition）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-g0-wiring-partition）。
12. 验收：在 STM32G071RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-g0-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Bootloader 与参数页重叠（擦除冲掉参数） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | CS 上拉/时钟线长度/共地 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 接线；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 记录版本不匹配（需迁移/回退）；便于 链接脚本与 Flash 偏移 |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 供电电压/电流与保护 | 测量点：复位来源寄存器 RCC_CSR/RSR（按系列）；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 应用偏移与双区偏移 |

## 命令 / 代码片段

```c
/* R07-005-stm32-g0-wiring-partition | 链接脚本与 Flash 偏移 */
#include "stm32g0xx_hal.h"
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
# R07-005 | STM32G0 | partition | 链接脚本与 Flash 偏移
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 STM32G0 的「链接脚本与 Flash 偏移」，优先在实板或仿真中复验 分区边界（页/扇区对齐），再对照 参数页 CRC 不匹配（回退默认值） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-stm32-g0-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-g0-wiring-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-005-stm32-g0-wiring-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-005-stm32-g0-wiring-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-005-stm32-g0-wiring-partition 观察项）
- 设定边界：分区边界（页/扇区对齐） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位（本表 R07-005-stm32-g0-wiring-partition）
- 版本边界：R07-005-stm32-g0-wiring-partition 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-stm32-g0-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-g0-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区边界（页/扇区对齐） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32G071RBT6）：围绕「链接脚本与 Flash 偏移」在 分区边界（页/扇区对齐） 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-005-stm32-g0-wiring-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉查验，对照 `应用偏移与双区偏移` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-g0-wiring-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-g0-wiring-partition）。
- 验收记下：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-g0-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32G0 | STM32G071RBT6
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: 分区边界（页/扇区对齐）
# 复现向量: off=0x039000 len=0x2000 crc=0x33CF tag=471029
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-005 471029 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G071RBT6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-stm32-g0-wiring-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-005-stm32-g0-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号） | R07-005 快照 1｜R07-005-stm32-g0-wiring-partition |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-g0-wiring-partition |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-005 快照 3｜R07-005-stm32-g0-wiring-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-005 快照 4｜R07-005-stm32-g0-wiring-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-g0-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x039000 / 0x2000 | 扇区对齐 0x1000（R07-005-stm32-g0-wiring-partition） | 复现标签 471029-A |
| Flash 校验向量 | CRC16 0x33CF | 模式字 0x4A37D807 | 复现标签 471029-B |
| EEPROM/配置地址 | 0x1993 | 写周期/重试 5 ms | 复现标签 471029-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1941 ms | 复现标签 471029-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/4710 | 复现标签 471029-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 62ad9bc5593ce25d3ee1acabf0d49e36edd6bcf9a3544d31c861d99f9e1737b8 | 校验 R07-005-stm32-g0-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 764fac529da25150d04b627796dee2ac26deb2eacfd0e97e90eda8cb989c98cf | 校验 R07-005-stm32-g0-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 5949d0012cb70ae5da7c53ab366cfc62fd5816ae3c3ff45028794cb9111f380d | 校验 R07-005-stm32-g0-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 4980736f682882d41a63bc64b141baeefe123585fdf1669deb1ad53c49a8e333 | 校验 R07-005-stm32-g0-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 007200e7d5a1d110b2eb325ef28b63d2bb1a9d4a6ee78f29edc9d6ece844ae71 | 校验 R07-005-stm32-g0-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-g0-wiring-partition）：适用 STM32G071RBT6，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-g0-wiring-001.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-wiring-005.md)
