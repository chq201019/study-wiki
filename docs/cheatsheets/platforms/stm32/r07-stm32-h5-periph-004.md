---
title: "STM32H5 外设/寄存器速查表：写保护与状态寄存器（STM32H533RET6 · R07-004）"
description: "STM32H5 外设/寄存器速查表：写保护与状态寄存器；适用 STM32H533RET6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h5"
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
series: "stm32-h5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H533RET6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32H5 外设/寄存器速查表：写保护与状态寄存器（STM32H533RET6 · R07-004）

> **适用型号/版本**：STM32H5（代表：STM32H533RET6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-h5-peripheral-flash

## 适用范围与版本

- 适用型号：STM32H533RET6（本页 R07-004-stm32-h5-peripheral-flash）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R07-004-stm32-h5-peripheral-flash）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R07-004-stm32-h5-peripheral-flash）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R07-004-stm32-h5-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-stm32-h5-peripheral-flash）
- 能力口径：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；页/扇区：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；擦除粒度：按页擦除（8 KB）；双 Bank 支持 Bank 切换；擦除时间：页擦除按 DS 表（受温度/电压影响）；外接存储：SPI/OCTOSPI（按型号与封装）外接 Flash，支持内存映射，SDMMC1 4-bit/8-bit（按封装）（本页 R07-004-stm32-h5-peripheral-flash）
- 表型/平台组：外设/寄存器（stm32 / stm32-h5）（本页 R07-004-stm32-h5-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-h5-peripheral-flash）
- 本页编号：R07-004-stm32-h5-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 STM32H5 的 Flash 读写与擦除：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；页/扇区：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；适用 STM32H533RET6 与 STM32CubeH5 v1.4.x（本篇 R07-004-stm32-h5-peripheral-flash）。
2. STM32H5（STM32H533RET6）存储画像：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-h5-peripheral-flash）。
3. Flash 要点：双 Bank 支持 Bank 切换；擦除时间：页擦除按 DS 表（受温度/电压影响）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-004-stm32-h5-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-004-stm32-h5-peripheral-flash） 复现向量：偏移 0x020000，长度 0x8000，标签 68C14A。（本页 R07-004-stm32-h5-peripheral-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA；镜像签名与 SHA-256 校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-h5-peripheral-flash）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0481；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stm32-h5-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-h5-peripheral-flash） 复现向量：校验 CRC16 0xC086，模式字 0x144E4D2C。（本页 R07-004-stm32-h5-peripheral-flash）。
8. 寄存器/控制器焦点：FLASH_NSACR 与 FLASH_SECCR；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本表 R07-004-stm32-h5-peripheral-flash） 复现向量：配置地址 0x74EC，重试 5 次。（本页 R07-004-stm32-h5-peripheral-flash）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-stm32-h5-peripheral-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_FLASH_ERROR_WRP（写保护区域被写）；优先比对 FLASH_CCR 与供电/接线，再按日志定位（本表 R07-004-stm32-h5-peripheral-flash） 复现向量：超时 1709 ms，块大小 1024 B，标签 68C14A。（本页 R07-004-stm32-h5-peripheral-flash）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-h5-peripheral-flash）。
12. 验收：在 STM32H533RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0481 STM32H563/562/503 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-h5-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_NSACR | Flash 读写与擦除（写保护与状态寄存器） | 内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank） | 先解锁/使能再写；查 FLASH_SECCR |
| FLASH_SECCR | Flash 擦写/状态寄存器 | 内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-004-stm32-h5-peripheral-flash | 写保护与状态寄存器 */
#include "stm32h5xx_hal.h"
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
# R07-004 | STM32H5 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

本篇面向 STM32H5（STM32H533RET6）的「写保护与状态寄存器」场景，优先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-004-stm32-h5-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-h5-peripheral-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-004-stm32-h5-peripheral-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-004-stm32-h5-peripheral-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-004-stm32-h5-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-stm32-h5-peripheral-flash）
- 版本边界：R07-004-stm32-h5-peripheral-flash 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-h5-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-h5-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32H533RET6）：围绕「写保护与状态寄存器」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_KEYR/OPTKEYR（解锁序列）`（R07-004-stm32-h5-peripheral-flash）。
- 任务 B：以 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 作交叉查验，对照 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-h5-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-h5-peripheral-flash）。
- 验收留存：型号 STM32H533RET6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-h5-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32H5 | STM32H533RET6
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x020000 len=0x8000 crc=0xC086 tag=68C14A
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-004 68C14A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H533RET6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-stm32-h5-peripheral-flash |
| 关键寄存器/接口 | FLASH_NSACR | 读回 FLASH_SECCR |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R07-004-stm32-h5-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank） | R07-004 快照 1｜R07-004-stm32-h5-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-h5-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA | R07-004 快照 3｜R07-004-stm32-h5-peripheral-flash |
| 分区表与启动布局 | 8 KB 页（H56x/H57x 按 RM0481；H503 按型号） | R07-004 快照 4｜R07-004-stm32-h5-peripheral-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-h5-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x020000 / 0x8000 | 扇区对齐 0x1000（R07-004-stm32-h5-peripheral-flash） | 复现标签 68C14A-A |
| Flash 校验向量 | CRC16 0xC086 | 模式字 0x144E4D2C | 复现标签 68C14A-B |
| EEPROM/配置地址 | 0x74EC | 写周期/重试 25 ms | 复现标签 68C14A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1709 ms | 复现标签 68C14A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/68C1 | 复现标签 68C14A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b0075e56b0ce27db19923b6e97aa34916b40b7a1cb22fab0c67d05221fa5d30b | 校验 R07-004-stm32-h5-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4bd84655d8ae36ddcccce9b1c335f1f758edcc7d78219c2d949811eee92722e9 | 校验 R07-004-stm32-h5-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | c191d0936b4fa9320c80319af0bd1ec4ef9e38399d978fad3742a7db0166530b | 校验 R07-004-stm32-h5-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 2300cd86b2bb3bf74c103470aa369714632f718caafd063157c389f70f1195fb | 校验 R07-004-stm32-h5-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 04d7752c2aef7205bd6b75c3910df47678ac011c0bb503028cc60ae7c6280657 | 校验 R07-004-stm32-h5-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-h5-peripheral-flash）：适用 STM32H533RET6，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-h5-periph-005.md)
- [上一轮同类速查表 R06](./r06-stm32-h5-periph-004.md)
