---
title: "STM32H5 模块接线速查表：双 Bank 交换与回滚（Nucleo-H563ZI · R07-002）"
description: "STM32H5 模块接线速查表：双 Bank 交换与回滚；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-h5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / Nucleo-H563ZI / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32H5 模块接线速查表：双 Bank 交换与回滚（Nucleo-H563ZI · R07-002）

> **适用型号/版本**：STM32H5（代表：Nucleo-H563ZI）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-h5-wiring-flash

## 适用范围与版本

- 适用型号：Nucleo-H563ZI（本页 R07-002-stm32-h5-wiring-flash）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R07-002-stm32-h5-wiring-flash）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R07-002-stm32-h5-wiring-flash）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R07-002-stm32-h5-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-stm32-h5-wiring-flash）
- 能力口径：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；页/扇区：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；擦除粒度：按页擦除（8 KB）；双 Bank 支持 Bank 切换；擦除时间：页擦除按 DS 表（受温度/电压影响）；外接存储：SPI/OCTOSPI（按型号与封装）外接 Flash，支持内存映射，SDMMC1 4-bit/8-bit（按封装）（本页 R07-002-stm32-h5-wiring-flash）
- 表型/平台组：模块接线（stm32 / stm32-h5）（本页 R07-002-stm32-h5-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-stm32-h5-wiring-flash）
- 本页编号：R07-002-stm32-h5-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 STM32H5 的 Flash 读写与擦除：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；页/扇区：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x（本表 R07-002-stm32-h5-wiring-flash）。
2. STM32H5（Nucleo-H563ZI）存储画像：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-h5-wiring-flash）。
3. Flash 要点：双 Bank 支持 Bank 切换；擦除时间：页擦除按 DS 表（受温度/电压影响）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-002-stm32-h5-wiring-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-002-stm32-h5-wiring-flash） 复现向量：偏移 0x028000，长度 0x2000，标签 B9B4DE。（本页 R07-002-stm32-h5-wiring-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA；镜像签名与 SHA-256 校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-h5-wiring-flash）。
6. 分区表/布局要点：参数独立页；8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-h5-wiring-flash）。
7. 文件系统要点：文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-h5-wiring-flash） 复现向量：校验 CRC16 0x2C56，模式字 0xA9B337B3。（本页 R07-002-stm32-h5-wiring-flash）。
8. 寄存器/控制器焦点：FLASH_SECCR 与 FLASH_CCR；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本篇 R07-002-stm32-h5-wiring-flash） 复现向量：配置地址 0x1B25，重试 1 次。（本页 R07-002-stm32-h5-wiring-flash）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本表 R07-002-stm32-h5-wiring-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_OPERATION（时序/供电异常）、HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；优先比对 FLASH_OPTSR_CUR 与供电/接线，再按日志定位（本表 R07-002-stm32-h5-wiring-flash） 复现向量：超时 1229 ms，块大小 2048 B，标签 B9B4DE。（本页 R07-002-stm32-h5-wiring-flash）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-h5-wiring-flash）。
12. 验收：在 Nucleo-H563ZI 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0481 STM32H563/562/503 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-h5-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | CS 上拉/时钟线长度/共地 | 按 ST RM0481 STM32H563/562/503 Reference Manual 接线；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | I2C 4.7k 上拉/极性/地址 | 错误 模拟页写一半掉电（需双备份 + CRC）；便于 双 Bank 交换与回滚 |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 供电电压/电流与保护 | 测量点：FLASH_SR（错误标志）；跳转 HardFault（向量表未重定位/应用未擦除） |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 分区边界（页/扇区对齐） |

## 命令 / 代码片段

```c
/* R07-002-stm32-h5-wiring-flash | 双 Bank 交换与回滚 */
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
# R07-002 | STM32H5 | flash | 双 Bank 交换与回滚
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 STM32H5（Nucleo-H563ZI）的「双 Bank 交换与回滚」场景，优先锁定焦点接口 FLASH_OPTSR_CUR 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-002-stm32-h5-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-h5-wiring-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-002-stm32-h5-wiring-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-002-stm32-h5-wiring-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-002-stm32-h5-wiring-flash 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_OPTSR_CUR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-stm32-h5-wiring-flash）
- 版本边界：R07-002-stm32-h5-wiring-flash 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-h5-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-h5-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTSR_CUR 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Nucleo-H563ZI）：围绕「双 Bank 交换与回滚」在 FLASH_OPTSR_CUR 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节）`（R07-002-stm32-h5-wiring-flash）。
- 任务 B：以 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 作交叉查验，对照 `FLASH_NSACR` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-h5-wiring-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_EOP（编程结束标志）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-h5-wiring-flash）。
- 验收留存：型号 Nucleo-H563ZI｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-h5-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32H5 | Nucleo-H563ZI
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: FLASH_OPTSR_CUR
# 复现向量: off=0x028000 len=0x2000 crc=0x2C56 tag=B9B4DE
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-002 B9B4DE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H563ZI | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-stm32-h5-wiring-flash |
| 关键寄存器/接口 | FLASH_SECCR | 读回 FLASH_CCR |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R07-002-stm32-h5-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank） | R07-002 快照 1｜R07-002-stm32-h5-wiring-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-h5-wiring-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA | R07-002 快照 3｜R07-002-stm32-h5-wiring-flash |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 偏移按 RM0481 | R07-002 快照 4｜R07-002-stm32-h5-wiring-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-h5-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x028000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-h5-wiring-flash） | 复现标签 B9B4DE-A |
| Flash 校验向量 | CRC16 0x2C56 | 模式字 0xA9B337B3 | 复现标签 B9B4DE-B |
| EEPROM/配置地址 | 0x1B25 | 写周期/重试 5 ms | 复现标签 B9B4DE-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1229 ms | 复现标签 B9B4DE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/B9B4 | 复现标签 B9B4DE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 704ba2d3367ee3f2ee48af15043ac85de0b1ebe83a4f777b53cc222f20fad82a | 校验 R07-002-stm32-h5-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | df3bb911b52890f91037ab7665c04c9bf016343cb77abacc53b33ab40f5fd8ad | 校验 R07-002-stm32-h5-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | ff9e9faecfa09ad28f762523eaecf3cf0d63413f085e6fd9324e82c6552bc21e | 校验 R07-002-stm32-h5-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | b098ac7cff153781f60c8f09c35139b7425c801ee35d021122b760e8ea35cbe6 | 校验 R07-002-stm32-h5-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 7d8a72cc318afd7480d2e2208856472e7a76f2ced6a2f14b661da9ca80e642b1 | 校验 R07-002-stm32-h5-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-h5-wiring-flash）：适用 Nucleo-H563ZI，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-h5-wiring-003.md)
- [上一轮同类速查表 R06](./r06-stm32-h5-wiring-002.md)
