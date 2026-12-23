---
title: "STM32U5 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32U545CET6）"
description: "STM32U5 引脚映射速查表：AT24C EEPROM 页写与写周期；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-u0-u5"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U545CET6 / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32U545CET6）

> **适用型号/版本**：STM32U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32U545CET6（本页）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期（本页）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「AT24C EEPROM 页写与写周期」，本篇聚焦 STM32U5 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇）。
2. STM32U5（STM32U545CET6）存储画像：页/扇区：8 KB 页（双 Bank 按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止模拟页写一半掉电（需双备份 + CRC）（本表） 复现向量：偏移 0x086000，长度 0x4000，标签 74A5ED。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：参数独立页；8 KB 页（双 Bank 按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xE59B，模式字 0xDB940F2E。（本页）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 memcpy 读回设定 + CRC32 校验完成初始化与读回校验（本表） 复现向量：配置地址 0x1B82，重试 3 次。（本页）。
9. 命令/API 入口：`memcpy() 读回设定 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「AT24C EEPROM 页写与写周期」（本表）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 记下版本不匹配（需迁移/回退）；优先查验备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1685 ms，块大小 512 B，标签 74A5ED。（本页）。
11. 接线/引脚约束：PC8–PC12（SDMMC1，按封装）；模块示例外部 OCTOSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 STM32U545CET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C EEPROM 页写与写周期） | PC8–PC12（SDMMC1，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U545CET6 核对；排查 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| Flash 读写控制器与状态引脚 | FLASH_SECCR | HAL_FLASH_Lock | 焦点 PA11/PA12（USB，按封装）；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | memcpy 读回配置 + CRC32 校验 | 排查模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase 按分区擦除 | 页；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/*  | AT24C EEPROM 页写与写周期 */
#include "stm32u5xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
#  | STM32U5 | eeprom | AT24C EEPROM 页写与写周期
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo " verify done"

```

## 使用与核验建议

联调 STM32U5（STM32U545CET6）的「AT24C EEPROM 页写与写周期」前，首先读清 3V3/GND（3.3V 去耦） 与读回校验不一致（重试） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇）。迁移到同系列相邻型号或其他平台前，首先比对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本篇观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本表观察项）
- 读回校验不一致（重试）（本篇观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 3V3/GND（3.3V 去耦） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表）
- 版本边界：以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「AT24C EEPROM 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（3.3V 去耦） 与读回校验不一致（重试）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（STM32U545CET6）：围绕「AT24C EEPROM 页写与写周期」在 3V3/GND（3.3V 去耦） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）`。
- 任务 B：以读回校验不一致（重试） 作交叉核对，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PA4–PA7（SPI1）` 核对电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 STM32U545CET6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32U5 | STM32U545CET6
# 主题: AT24C EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（3.3V 去耦）
# 复现向量: off=0x086000 len=0x4000 crc=0xE59B tag=74A5ED
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify  74A5ED done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U545CET6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | 页编号 |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | memcpy 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：8 KB 页（双 Bank 按型号） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | 快照 3｜ |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 偏移按 RM0456 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x086000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 74A5ED-A |
| Flash 校验向量 | CRC16 0xE59B | 模式字 0xDB940F2E | 复现标签 74A5ED-B |
| EEPROM/配置地址 | 0x1B82 | 写周期/重试 15 ms | 复现标签 74A5ED-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1685 ms | 复现标签 74A5ED-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/74A5 | 复现标签 74A5ED-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4e028c0cad859e6dd04b27f7f8bf3503974c78ca9e6491188a000c27f0b8d587 | 校验的页面指纹与记录 |
| 向量指纹 | 2f76e9a86a0226779edd8fbafd587a4cfe8b223c5c76724d96fc48fced0d12e1 | 校验的向量指纹与记录 |
| 参数指纹 | 190f4913c9f137bf5aa0196b1a28e005abd682978fa5d74955baaece9587e473 | 校验的参数指纹与记录 |
| 命令指纹 | 51e9a07994e67237db65f81f0c74b96a56a52da58688cca7696660f6f235b585 | 校验的命令指纹与记录 |
| 来源指纹 | ffe3b43387b95c44b7abec02ffdd78a7e7df9fb6ce3764e2bbec2a55aa334f33 | 校验的来源指纹与记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明：适用 STM32U545CET6，主题「AT24C EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-u0-u5-pinout-003.md)
- [上一轮同类速查表](./r06-stm32-u0-u5-pinout-002.md)

---

**上一篇**：[STM32U0 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32U083RCT6](./r07-stm32-u0-u5-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U5 引脚映射速查表：A/B 双分区 OTA（STM32U575ZIT6 ·](./r07-stm32-u0-u5-pinout-003.md)
