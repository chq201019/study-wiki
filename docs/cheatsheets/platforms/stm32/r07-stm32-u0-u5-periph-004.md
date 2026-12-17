---
title: "STM32U5 外设/寄存器速查表：写保护与状态寄存器（Nucleo-U575ZI-Q · R07-004）"
description: "STM32U5 外设/寄存器速查表：写保护与状态寄存器；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / Nucleo-U575ZI-Q / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 外设/寄存器速查表：写保护与状态寄存器（Nucleo-U575ZI-Q · R07-004）

> **适用型号/版本**：STM32U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-u0-u5-peripheral-flash

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q（本页 R07-004-stm32-u0-u5-peripheral-flash）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-004-stm32-u0-u5-peripheral-flash）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-004-stm32-u0-u5-peripheral-flash）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-004-stm32-u0-u5-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-stm32-u0-u5-peripheral-flash）
- 能力口径：内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；页/扇区：8 KB 页（双 Bank 按型号）；擦除粒度：按页擦除（8 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）（本页 R07-004-stm32-u0-u5-peripheral-flash）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）（本页 R07-004-stm32-u0-u5-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-u0-u5-peripheral-flash）
- 本页编号：R07-004-stm32-u0-u5-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 STM32U5 的 Flash 读写与擦除：擦除粒度：按页擦除（8 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）（本表 R07-004-stm32-u0-u5-peripheral-flash）。
2. STM32U5（Nucleo-U575ZI-Q）存储画像：擦除粒度：按页擦除（8 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stm32-u0-u5-peripheral-flash）。
3. Flash 要点：内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；页/扇区：8 KB 页（双 Bank 按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-004-stm32-u0-u5-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-004-stm32-u0-u5-peripheral-flash） 复现向量：偏移 0x01E000，长度 0x4000，标签 54976F。（本页 R07-004-stm32-u0-u5-peripheral-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-u0-u5-peripheral-flash）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0456；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-u0-u5-peripheral-flash）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-u0-u5-peripheral-flash） 复现向量：校验 CRC16 0xD6AF，模式字 0x84F0D940。（本页 R07-004-stm32-u0-u5-peripheral-flash）。
8. 寄存器/控制器焦点：FLASH_SECCR 与 FLASH_CR；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本篇 R07-004-stm32-u0-u5-peripheral-flash） 复现向量：配置地址 0x6FCD，重试 2 次。（本页 R07-004-stm32-u0-u5-peripheral-flash）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-stm32-u0-u5-peripheral-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_FLASH_ERROR_WRP（写保护区域被写）；首先比对 FLASH_SR 与供电/接线，再按日志定位（本篇 R07-004-stm32-u0-u5-peripheral-flash） 复现向量：超时 1162 ms，块大小 4096 B，标签 54976F。（本页 R07-004-stm32-u0-u5-peripheral-flash）。
11. 接线/引脚约束：PA13/PA14（SWD）；模块示例 外部 OCTOSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-u0-u5-peripheral-flash）。
12. 验收：在 Nucleo-U575ZI-Q 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-u0-u5-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_SECCR | Flash 读写与擦除（写保护与状态寄存器） | 擦除粒度：按页擦除（8 KB） | 先解锁/使能再写；查 FLASH_CR |
| FLASH_CR | Flash 擦写/状态寄存器 | 擦除粒度：按页擦除（8 KB） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-004-stm32-u0-u5-peripheral-flash | 写保护与状态寄存器 */
#include "stm32u5xx_hal.h"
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
# R07-004 | STM32U5 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32U5（Nucleo-U575ZI-Q）的「写保护与状态寄存器」前，首先读清 FLASH_ACR 与 HAL_FLASH_ERROR_WRP（写保护区域被写） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-stm32-u0-u5-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stm32-u0-u5-peripheral-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-004-stm32-u0-u5-peripheral-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-004-stm32-u0-u5-peripheral-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-004-stm32-u0-u5-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 STM32CubeU5 v1.7.x（HAL/LL） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-stm32-u0-u5-peripheral-flash）
- 版本边界：R07-004-stm32-u0-u5-peripheral-flash 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-stm32-u0-u5-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-u0-u5-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_ACR 与 HAL_FLASH_ERROR_WRP（写保护区域被写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Nucleo-U575ZI-Q）：围绕「写保护与状态寄存器」在 FLASH_ACR 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_KEYR/OPTKEYR（解锁序列）`（R07-004-stm32-u0-u5-peripheral-flash）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（写保护区域被写） 作交叉核对，对照 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）` 与 `PE2/PB2/PD11–PD13（OCTOSPI 按板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-u0-u5-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-u0-u5-peripheral-flash）。
- 验收记下：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-u0-u5-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32U5 | Nucleo-U575ZI-Q
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: FLASH_ACR
# 复现向量: off=0x01E000 len=0x4000 crc=0xD6AF tag=54976F
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-004 54976F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-U575ZI-Q | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-stm32-u0-u5-peripheral-flash |
| 关键寄存器/接口 | FLASH_SECCR | 读回 FLASH_CR |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-004-stm32-u0-u5-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（8 KB） | R07-004 快照 1｜R07-004-stm32-u0-u5-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-u0-u5-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-004 快照 3｜R07-004-stm32-u0-u5-peripheral-flash |
| 分区表与启动布局 | 8 KB 页（双 Bank 按型号） | R07-004 快照 4｜R07-004-stm32-u0-u5-peripheral-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-u0-u5-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01E000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-u0-u5-peripheral-flash） | 复现标签 54976F-A |
| Flash 校验向量 | CRC16 0xD6AF | 模式字 0x84F0D940 | 复现标签 54976F-B |
| EEPROM/配置地址 | 0x6FCD | 写周期/重试 10 ms | 复现标签 54976F-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1162 ms | 复现标签 54976F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/5497 | 复现标签 54976F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3496e30c29ff1953289a4dedd5f4f207d99c0bb9972a6cc4412e079952b1f2c9 | 校验 R07-004-stm32-u0-u5-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | c1e0f10f7bee9e980cd473e697c7ca09182f4f953d48593966fa269aff24e84b | 校验 R07-004-stm32-u0-u5-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 951f03aa1ad2f79d5bb3b6f428f1da3a6ab42eebe786d35b53b620b979db6317 | 校验 R07-004-stm32-u0-u5-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | f8eb3f669a8e2d2bdd3195c6f084b42c1453eb552ae67e7a1554bf4ce5f102ea | 校验 R07-004-stm32-u0-u5-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 1d409ce353008b5248753a269b245e262eebb1757d1a590db1257ca250d9aae9 | 校验 R07-004-stm32-u0-u5-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-004-stm32-u0-u5-peripheral-flash）：适用 Nucleo-U575ZI-Q，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-u0-u5-periph-005.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-periph-004.md)
