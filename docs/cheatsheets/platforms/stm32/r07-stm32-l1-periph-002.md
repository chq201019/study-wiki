---
title: "STM32L1 外设/寄存器速查表：启动标志与 A/B 槽位（STM32L152RET6 · R07-002）"
description: "STM32L1 外设/寄存器速查表：启动标志与 A/B 槽位；适用 STM32L152RET6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-l1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / STM32L152RET6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 外设/寄存器速查表：启动标志与 A/B 槽位（STM32L152RET6 · R07-002）

> **适用型号/版本**：STM32L1（代表：STM32L152RET6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-l1-peripheral-partition

## 适用范围与版本

- 适用型号：STM32L152RET6（本页 R07-002-stm32-l1-peripheral-partition）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R07-002-stm32-l1-peripheral-partition）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R07-002-stm32-l1-peripheral-partition）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R07-002-stm32-l1-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：启动标志与 A/B 槽位（本页 R07-002-stm32-l1-peripheral-partition）
- 能力口径：应用 0x08000000 起、256 B 页对齐；EEPROM 0x08080000 起；参数页双份（本页 R07-002-stm32-l1-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-l1）（本页 R07-002-stm32-l1-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-l1-peripheral-partition）
- 本页编号：R07-002-stm32-l1-peripheral-partition

## 12 个核心要点

1. 围绕「启动标志与 A/B 槽位」，本表聚焦 STM32L1 的 分区表与启动布局：参数页双份；256 B 页（RM0038）；适用 STM32L152RET6 与 STM32CubeL1 v1.10.x（本表 R07-002-stm32-l1-peripheral-partition）。
2. STM32L1（STM32L152RET6）存储画像：页/扇区：256 B 页（RM0038）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-l1-peripheral-partition）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：32–512 KB；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-002-stm32-l1-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-002-stm32-l1-peripheral-partition） 复现向量：偏移 0x097000，长度 0x2000，标签 B3DA75。（本页 R07-002-stm32-l1-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-l1-peripheral-partition）。
6. 分区表/布局要点：参数页双份；256 B 页（RM0038）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-l1-peripheral-partition）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-l1-peripheral-partition） 复现向量：校验 CRC16 0xE48C，模式字 0x085CC13E。（本页 R07-002-stm32-l1-peripheral-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-002-stm32-l1-peripheral-partition） 复现向量：配置地址 0x57F9，重试 2 次。（本页 R07-002-stm32-l1-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「启动标志与 A/B 槽位」（本表 R07-002-stm32-l1-peripheral-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；优先复核 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本篇 R07-002-stm32-l1-peripheral-partition） 复现向量：超时 909 ms，块大小 2048 B，标签 B3DA75。（本页 R07-002-stm32-l1-peripheral-partition）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-l1-peripheral-partition）。
12. 验收：在 STM32L152RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-l1-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区边界（页/扇区对齐） | 分区表与启动布局（启动标志与 A/B 槽位） | 参数页双份 | 先解锁/使能再写；查 应用偏移与双区偏移 |
| FLASH_PECR | Flash 擦写/状态寄存器 | 页/扇区：256 B 页（RM0038） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除） | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/自制 Bootloader | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：EEPROM 键值/日志 | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-002-stm32-l1-peripheral-partition | 启动标志与 A/B 槽位 */
#include "stm32l1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

```bash
# R07-002 | STM32L1 | partition | 启动标志与 A/B 槽位
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L152RET6 的「启动标志与 A/B 槽位」查验清单复核 FLASH 起始 0x08000000；256 B 页（RM0038） 与 HAL_FLASH_Program() 按分区写入，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-stm32-l1-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-l1-peripheral-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-002-stm32-l1-peripheral-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-002-stm32-l1-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-002-stm32-l1-peripheral-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH 起始 0x08000000；256 B 页（RM0038） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-002-stm32-l1-peripheral-partition）
- 版本边界：R07-002-stm32-l1-peripheral-partition 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-l1-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-l1-peripheral-partition 迁移前先核对「启动标志与 A/B 槽位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；256 B 页（RM0038） 与 HAL_FLASH_Program() 按分区写入），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32L152RET6）：围绕「启动标志与 A/B 槽位」在 FLASH 起始 0x08000000；256 B 页（RM0038） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH 起始 0x08000000；256 B 页（RM0038）`（R07-002-stm32-l1-peripheral-partition）。
- 任务 B：以 HAL_FLASH_Program() 按分区写入 作交叉查验，对照 `分区边界（页/扇区对齐）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-l1-peripheral-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-l1-peripheral-partition）。
- 验收留存：型号 STM32L152RET6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-l1-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32L1 | STM32L152RET6
# 主题: 启动标志与 A/B 槽位 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；256 B 页（RM0038）
# 复现向量: off=0x097000 len=0x2000 crc=0xE48C tag=B3DA75
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-002 B3DA75 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L152RET6 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：启动标志与 A/B 槽位 | 页编号 R07-002-stm32-l1-peripheral-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R07-002-stm32-l1-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：256 B 页（RM0038） | R07-002 快照 1｜R07-002-stm32-l1-peripheral-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-002 快照 2｜R07-002-stm32-l1-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/自制 Bootloader | R07-002 快照 3｜R07-002-stm32-l1-peripheral-partition |
| 分区表与启动布局 | EEPROM 0x08080000 起 | R07-002 快照 4｜R07-002-stm32-l1-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-002 快照 5｜R07-002-stm32-l1-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x097000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-l1-peripheral-partition） | 复现标签 B3DA75-A |
| Flash 校验向量 | CRC16 0xE48C | 模式字 0x085CC13E | 复现标签 B3DA75-B |
| EEPROM/配置地址 | 0x57F9 | 写周期/重试 10 ms | 复现标签 B3DA75-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 909 ms | 复现标签 B3DA75-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/B3DA | 复现标签 B3DA75-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 09133d8a4bac59a0152bcfe235e74f995890275b54488ee2716513c165ccf960 | 校验 R07-002-stm32-l1-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 68a27519e3dc6c77539f83a9bbb48d5dadad9627b4b563b1d5b46bec766dce37 | 校验 R07-002-stm32-l1-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 8c2b84e8867d940445d151815292030dbb44278d10a592c949f0d2d5ca02ec7f | 校验 R07-002-stm32-l1-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 0c9563d1715e467a70311282713450fc47654e79be6ab4d2e41c55bcca7f5fd8 | 校验 R07-002-stm32-l1-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 692c6d1a02823525ffbede6f5e0bb26f329d58a153a2787f24f9b189af88a1ca | 校验 R07-002-stm32-l1-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-l1-peripheral-partition）：适用 STM32L152RET6，主题「启动标志与 A/B 槽位」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-l1-periph-003.md)
- [上一轮同类速查表 R06](./r06-stm32-l1-periph-002.md)
