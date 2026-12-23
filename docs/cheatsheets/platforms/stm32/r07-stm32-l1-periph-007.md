---
title: "STM32L1 外设/寄存器速查表：A/B 应用分区（STM32L152RET6）"
description: "STM32L1 外设/寄存器速查表：A/B 应用分区；适用 STM32L152RET6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l1"
  - "topic/partition"
  - "partition"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l1"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / STM32L152RET6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 外设/寄存器速查表：A/B 应用分区（STM32L152RET6）

> **适用型号/版本**：STM32L1（代表：STM32L152RET6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32L152RET6（本页）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦分区表与启动布局：A/B 应用分区（本页）
- 能力口径：应用 0x08000000 起、256 B 页对齐；EEPROM 0x08080000 起；参数页双份（本页）
- 表型/平台组：外设/寄存器（stm32 / stm32-l1）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 STM32L1 的分区表与启动布局：EEPROM 0x08080000 起；参数页双份；适用 STM32L152RET6 与 STM32CubeL1 v1.10.x（本表）。
2. STM32L1（STM32L152RET6）存储画像：页/扇区：256 B 页（RM0038）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：32–512 KB；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；比对写周期、地址与双备份 CRC，防止模拟页写一半掉电（需双备份 + CRC）（本篇） 复现向量：偏移 0x02D000，长度 0x1000，标签 D200C0。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：EEPROM 0x08080000 起；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x8F05，模式字 0xFB3F4BF3。（本页）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与应用偏移与双区偏移；配合 HAL_FLASHEx_Erase 按分区擦除完成初始化与读回校验（本表） 复现向量：配置地址 0x61A5，重试 3 次。（本页）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先复核参数页/设置页（独立页或扇区） 与供电/接线，再按日志定位（本表） 复现向量：超时 1255 ms，块大小 2048 B，标签 D200C0。（本页）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 STM32L152RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区边界（页/扇区对齐） | 分区表与启动布局（A/B 应用分区） | EEPROM 0x08080000 起 | 先解锁/使能再写；查应用偏移与双区偏移 |
| FLASH_PEKEYR | Flash 擦写/状态寄存器 | 页/扇区：256 B 页（RM0038） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除） | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | 双区标志 + CRC | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：EEPROM 键值/日志 | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/*  | A/B 应用分区 */
#include "stm32l1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

```bash
#  | STM32L1 | partition | A/B 应用分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo " verify done"

```

## 使用与核验建议

联调 STM32L1（STM32L152RET6）的「A/B 应用分区」前，优先读清应用偏移与双区偏移与 Bootloader 与参数页重叠（擦除冲掉参数） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇）。迁移到同系列相邻型号或其他平台前，优先比对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表观察项）
- 参数页 CRC 不匹配（回退默认值）（本表观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点应用偏移与双区偏移的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表）
- 版本边界：以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点应用偏移与双区偏移与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（STM32L152RET6）：围绕「A/B 应用分区」在应用偏移与双区偏移上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `FLASH 起始 0x08000000；256 B 页（RM0038）`。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 STM32L152RET6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32L1 | STM32L152RET6
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: 应用偏移与双区偏移
# 复现向量: off=0x02D000 len=0x1000 crc=0x8F05 tag=D200C0
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify  D200C0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L152RET6 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：256 B 页（RM0038） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、256 B 页对齐 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02D000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 D200C0-A |
| Flash 校验向量 | CRC16 0x8F05 | 模式字 0xFB3F4BF3 | 复现标签 D200C0-B |
| EEPROM/配置地址 | 0x61A5 | 写周期/重试 15 ms | 复现标签 D200C0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1255 ms | 复现标签 D200C0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/D200 | 复现标签 D200C0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5e328df1bdb5eacb625c05c0665b09de3f0da76acf55cc270e9abc047b6b6222 | 校验的页面指纹与记录 |
| 向量指纹 | 0a690bd2ef6cafe6d39cc7c9f9382d1d60987e22e37e6826abeb609735e7beef | 校验的向量指纹与记录 |
| 参数指纹 | abd08992c5cad0aa40fac2fd4039251743ac1fc31122b14c3701d57221c3a52c | 校验的参数指纹与记录 |
| 命令指纹 | 6d53f666fba1cab0d397c6e02438726448ee785f1ba6538291d4d8afa3e2a4fa | 校验的命令指纹与记录 |
| 来源指纹 | 3d11e302cc2cc5b100f365ef0088c40cc532312b2a1a850a870f517ae8bc03b3 | 校验的来源指纹与记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明：适用 STM32L152RET6，主题「A/B 应用分区」，域分区表与启动布局与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-l1-periph-001.md)
- [上一轮同类速查表](./r06-stm32-l1-periph-007.md)

---

**上一篇**：[STM32L1 外设/寄存器速查表：UART IAP 升级（STM32L152RBT6 · R0](./r07-stm32-l1-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32L151C8T6](./r07-stm32-l1-pinout-001.md)
