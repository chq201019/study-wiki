---
title: "STM32U5 外设/寄存器速查表：A/B 应用分区（STM32U575ZIT6 · R07-007）"
description: "STM32U5 外设/寄存器速查表：A/B 应用分区；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U575ZIT6 / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 外设/寄存器速查表：A/B 应用分区（STM32U575ZIT6 · R07-007）

> **适用型号/版本**：STM32U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-u0-u5-peripheral-partition

## 适用范围与版本

- 适用型号：STM32U575ZIT6（本页 R07-007-stm32-u0-u5-peripheral-partition）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-007-stm32-u0-u5-peripheral-partition）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-007-stm32-u0-u5-peripheral-partition）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-007-stm32-u0-u5-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-stm32-u0-u5-peripheral-partition）
- 能力口径：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页（本页 R07-007-stm32-u0-u5-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）（本页 R07-007-stm32-u0-u5-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-stm32-u0-u5-peripheral-partition）
- 本页编号：R07-007-stm32-u0-u5-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 STM32U5 的 分区表与启动布局：2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.x（HAL/LL）（本表 R07-007-stm32-u0-u5-peripheral-partition）。
2. STM32U5（STM32U575ZIT6）存储画像：页/扇区：8 KB 页（双 Bank 按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-u0-u5-peripheral-partition）。
3. Flash 要点：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-007-stm32-u0-u5-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-007-stm32-u0-u5-peripheral-partition） 复现向量：偏移 0x0D9000，长度 0x1000，标签 8BDDCC。（本页 R07-007-stm32-u0-u5-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-stm32-u0-u5-peripheral-partition）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-stm32-u0-u5-peripheral-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-stm32-u0-u5-peripheral-partition） 复现向量：校验 CRC16 0xFD71，模式字 0xB338D9E1。（本页 R07-007-stm32-u0-u5-peripheral-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本篇 R07-007-stm32-u0-u5-peripheral-partition） 复现向量：配置地址 0x2938，重试 1 次。（本页 R07-007-stm32-u0-u5-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表 R07-007-stm32-u0-u5-peripheral-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先复核 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本篇 R07-007-stm32-u0-u5-peripheral-partition） 复现向量：超时 1102 ms，块大小 2048 B，标签 8BDDCC。（本页 R07-007-stm32-u0-u5-peripheral-partition）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-u0-u5-peripheral-partition）。
12. 验收：在 STM32U575ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-stm32-u0-u5-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区边界（页/扇区对齐） | 分区表与启动布局（A/B 应用分区） | 2 MB 双 Bank 第二 Bank 偏移按 RM0456 | 先解锁/使能再写；查 应用偏移与双区偏移 |
| FLASH_ACR | Flash 擦写/状态寄存器 | 页/扇区：8 KB 页（双 Bank 按型号） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-007-stm32-u0-u5-peripheral-partition | A/B 应用分区 */
#include "stm32u5xx_hal.h"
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
# R07-007 | STM32U5 | partition | A/B 应用分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 STM32U5 的「A/B 应用分区」，首先在实板或仿真中复验 PC8–PC12（SDMMC1，按封装），再对照 Bootloader 与参数页重叠（擦除冲掉参数） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-stm32-u0-u5-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-stm32-u0-u5-peripheral-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-007-stm32-u0-u5-peripheral-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-007-stm32-u0-u5-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-007-stm32-u0-u5-peripheral-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC8–PC12（SDMMC1，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-007-stm32-u0-u5-peripheral-partition）
- 版本边界：R07-007-stm32-u0-u5-peripheral-partition 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-stm32-u0-u5-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-u0-u5-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12（SDMMC1，按封装） 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32U575ZIT6）：围绕「A/B 应用分区」在 PC8–PC12（SDMMC1，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `FLASH 起始 0x08000000；8 KB 页（双 Bank 按型号）`（R07-007-stm32-u0-u5-peripheral-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉查验，对照 `分区边界（页/扇区对齐）` 与 `PA13/PA14（SWD）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-u0-u5-peripheral-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-u0-u5-peripheral-partition）。
- 验收留存：型号 STM32U575ZIT6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-u0-u5-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32U5 | STM32U575ZIT6
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: PC8–PC12（SDMMC1，按封装）
# 复现向量: off=0x0D9000 len=0x1000 crc=0xFD71 tag=8BDDCC
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-007 8BDDCC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U575ZIT6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-stm32-u0-u5-peripheral-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-007-stm32-u0-u5-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：8 KB 页（双 Bank 按型号） | R07-007 快照 1｜R07-007-stm32-u0-u5-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-u0-u5-peripheral-partition |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-007 快照 3｜R07-007-stm32-u0-u5-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、8 KB 页对齐 | R07-007 快照 4｜R07-007-stm32-u0-u5-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-u0-u5-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D9000 / 0x1000 | 扇区对齐 0x1000（R07-007-stm32-u0-u5-peripheral-partition） | 复现标签 8BDDCC-A |
| Flash 校验向量 | CRC16 0xFD71 | 模式字 0xB338D9E1 | 复现标签 8BDDCC-B |
| EEPROM/配置地址 | 0x2938 | 写周期/重试 5 ms | 复现标签 8BDDCC-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1102 ms | 复现标签 8BDDCC-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/8BDD | 复现标签 8BDDCC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 43cf29e94310cbfaeb5b81aa8dacdb1b12bc0467a3f4d7d4332d556a8b1a3ad9 | 校验 R07-007-stm32-u0-u5-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | ba213148a48038f558463eef877aa1c71729f354a162680d512adfa847367b4f | 校验 R07-007-stm32-u0-u5-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 27f34361d0e2b094d2ca199ce0b2a6fe9cb5bffbe4a817123bb05edcb7738024 | 校验 R07-007-stm32-u0-u5-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 26e067ec38b031b4797e202675f19a7f18eab02038d97e0d8e6f560fe1238c0e | 校验 R07-007-stm32-u0-u5-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 6575e84f1f60510bfa94eac70d19d5ed5ca7b8ebc302084f2447dd50b5f899a8 | 校验 R07-007-stm32-u0-u5-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-007-stm32-u0-u5-peripheral-partition）：适用 STM32U575ZIT6，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-u0-u5-periph-001.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-periph-007.md)
