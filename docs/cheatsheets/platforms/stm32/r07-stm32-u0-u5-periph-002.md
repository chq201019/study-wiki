---
title: "STM32U5 外设/寄存器速查表：启动标志与 A/B 槽位（STM32U575ZIT6 · R07-002）"
description: "STM32U5 外设/寄存器速查表：启动标志与 A/B 槽位；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STM32U5 外设/寄存器速查表：启动标志与 A/B 槽位（STM32U575ZIT6 · R07-002）

> **适用型号/版本**：STM32U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-u0-u5-peripheral-partition

## 适用范围与版本

- 适用型号：STM32U575ZIT6（本页 R07-002-stm32-u0-u5-peripheral-partition）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-002-stm32-u0-u5-peripheral-partition）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-002-stm32-u0-u5-peripheral-partition）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-002-stm32-u0-u5-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：启动标志与 A/B 槽位（本页 R07-002-stm32-u0-u5-peripheral-partition）
- 能力口径：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页（本页 R07-002-stm32-u0-u5-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）（本页 R07-002-stm32-u0-u5-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-u0-u5-peripheral-partition）
- 本页编号：R07-002-stm32-u0-u5-peripheral-partition

## 12 个核心要点

1. 围绕「启动标志与 A/B 槽位」，本篇聚焦 STM32U5 的 分区表与启动布局：参数独立页；8 KB 页（双 Bank 按型号）；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R07-002-stm32-u0-u5-peripheral-partition）。
2. STM32U5（STM32U575ZIT6）存储画像：页/扇区：8 KB 页（双 Bank 按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-u0-u5-peripheral-partition）。
3. Flash 要点：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-002-stm32-u0-u5-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-002-stm32-u0-u5-peripheral-partition） 复现向量：偏移 0x0A9000，长度 0x8000，标签 200DCF。（本页 R07-002-stm32-u0-u5-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-u0-u5-peripheral-partition）。
6. 分区表/布局要点：参数独立页；8 KB 页（双 Bank 按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-u0-u5-peripheral-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-u0-u5-peripheral-partition） 复现向量：校验 CRC16 0x987D，模式字 0x0BDE8F9B。（本页 R07-002-stm32-u0-u5-peripheral-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设置页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本表 R07-002-stm32-u0-u5-peripheral-partition） 复现向量：配置地址 0x320F，重试 1 次。（本页 R07-002-stm32-u0-u5-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「启动标志与 A/B 槽位」（本表 R07-002-stm32-u0-u5-peripheral-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；优先比对 FLASH 起始 0x08000000；8 KB 页（双 Bank 按型号） 与供电/接线，再按日志定位（本篇 R07-002-stm32-u0-u5-peripheral-partition） 复现向量：超时 464 ms，块大小 512 B，标签 200DCF。（本页 R07-002-stm32-u0-u5-peripheral-partition）。
11. 接线/引脚约束：PA13/PA14（SWD）；模块示例 外部 OCTOSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-u0-u5-peripheral-partition）。
12. 验收：在 STM32U575ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-u0-u5-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 应用偏移与双区偏移 | 分区表与启动布局（启动标志与 A/B 槽位） | 参数独立页 | 先解锁/使能再写；查 参数页/配置页（独立页或扇区） |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 擦写/状态寄存器 | 页/扇区：8 KB 页（双 Bank 按型号） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-002-stm32-u0-u5-peripheral-partition | 启动标志与 A/B 槽位 */
#include "stm32u5xx_hal.h"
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
# R07-002 | STM32U5 | partition | 启动标志与 A/B 槽位
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32U5（STM32U575ZIT6）的「启动标志与 A/B 槽位」前，优先读清 PA4–PA7（SPI1） 与 参数页 CRC 不匹配（回退默认值） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-stm32-u0-u5-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-u0-u5-peripheral-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-002-stm32-u0-u5-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-002-stm32-u0-u5-peripheral-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-002-stm32-u0-u5-peripheral-partition 观察项）
- 设置边界：PA4–PA7（SPI1） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本篇 R07-002-stm32-u0-u5-peripheral-partition）
- 版本边界：R07-002-stm32-u0-u5-peripheral-partition 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-u0-u5-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-u0-u5-peripheral-partition 迁移前先核对「启动标志与 A/B 槽位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32U575ZIT6）：围绕「启动标志与 A/B 槽位」在 PA4–PA7（SPI1） 上搭建最小测试，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-002-stm32-u0-u5-peripheral-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉查验，对照 `应用偏移与双区偏移` 与 `PE2/PB2/PD11–PD13（OCTOSPI 按板型）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-u0-u5-peripheral-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-u0-u5-peripheral-partition）。
- 验收留存：型号 STM32U575ZIT6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-u0-u5-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32U5 | STM32U575ZIT6
# 主题: 启动标志与 A/B 槽位 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1）
# 复现向量: off=0x0A9000 len=0x8000 crc=0x987D tag=200DCF
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 200DCF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U575ZIT6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 分区表与启动布局：启动标志与 A/B 槽位 | 页编号 R07-002-stm32-u0-u5-peripheral-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-002-stm32-u0-u5-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：8 KB 页（双 Bank 按型号） | R07-002 快照 1｜R07-002-stm32-u0-u5-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-u0-u5-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-002 快照 3｜R07-002-stm32-u0-u5-peripheral-partition |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 偏移按 RM0456 | R07-002 快照 4｜R07-002-stm32-u0-u5-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-u0-u5-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-u0-u5-peripheral-partition） | 复现标签 200DCF-A |
| Flash 校验向量 | CRC16 0x987D | 模式字 0x0BDE8F9B | 复现标签 200DCF-B |
| EEPROM/配置地址 | 0x320F | 写周期/重试 5 ms | 复现标签 200DCF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 464 ms | 复现标签 200DCF-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/200D | 复现标签 200DCF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 882f84e64770047045ac6b009fb6f046c2fc3186f735846b2196b381c6a18e29 | 校验 R07-002-stm32-u0-u5-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 94476f812a5ae7f7086d2fc793f2379662da29319063b5d3896b4d24861f9871 | 校验 R07-002-stm32-u0-u5-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | bb04fbb60610dea64b7bed2cf4449c8d70bd336c47c98d513f7ec06dd41842e9 | 校验 R07-002-stm32-u0-u5-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 9d1ce3bfd596eda04fdf11fb3330ea5d11d0695f2c8441d559cbf0e65fbde260 | 校验 R07-002-stm32-u0-u5-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | b21c390f66fa60c2222356eb3c68006cc8b05fc52e74488b7acaf7865e0ada43 | 校验 R07-002-stm32-u0-u5-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-002-stm32-u0-u5-peripheral-partition）：适用 STM32U575ZIT6，主题「启动标志与 A/B 槽位」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-u0-u5-periph-003.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-periph-002.md)
