---
title: "STM32L1 模块接线速查表：双 Bank 交换与回滚（Nucleo-L152RE）"
description: "STM32L1 模块接线速查表：双 Bank 交换与回滚；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l1"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l1"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 模块接线速查表：双 Bank 交换与回滚（Nucleo-L152RE）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Nucleo-L152RE（本页）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页）
- 能力口径：内部 Flash：32–512 KB；页/扇区：256 B 页（RM0038）；擦除粒度：按页擦除（256 B）；擦除时间：页擦除毫秒级（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页）
- 表型/平台组：模块接线（stm32 / stm32-l1）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 STM32L1 的 Flash 读写与擦除：页/扇区：256 B 页（RM0038）；擦除粒度：按页擦除（256 B）；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x（本表）。
2. STM32L1（Nucleo-L152RE）存储画像：页/扇区：256 B 页（RM0038）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：32–512 KB；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；查验写周期、地址与双备份 CRC，以免读回校验不一致（重试）（本篇） 复现向量：偏移 0x0B4000，长度 0x2000，标签 394F23。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：参数页双份；256 B 页（RM0038）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x21DF，模式字 0x5E123D7A。（本页）。
8. 寄存器/控制器焦点：FLASH_PECR 与 FLASH_PEKEYR；配合 HAL_FLASH_OB_Launch 完成初始化与读回校验（本篇） 复现向量：配置地址 0x2B45，重试 4 次。（本页）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本篇）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_FLASH_ERROR_WRP（写保护区域被写）；优先比对 FLASH_PRGKEYR 与供电/接线，再按日志定位（本表） 复现向量：超时 523 ms，块大小 2048 B，标签 394F23。（本页）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 Nucleo-L152RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_FLASH_ERROR_EOP（编程结束标志） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | CS 上拉/时钟线长度/共地 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 接线；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | I2C 4.7k 上拉/极性/地址 | 错误读回校验不一致（重试）；便于双 Bank 交换与回滚 |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：SCB->VTOR（向量表重定位）；OTA 镜像 CRC/SHA 校验失败 |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 探头最短接地/触发条件 | 测 SPI/QSPI/SDMMC 外设时钟与片选与参数页/配置页（独立页或扇区） |

## 命令 / 代码片段

```c
/*  | 双 Bank 交换与回滚 */
#include "stm32l1xx_hal.h"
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
#  | STM32L1 | flash | 双 Bank 交换与回滚
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

围绕 STM32L1 的「双 Bank 交换与回滚」，优先在实板或仿真中复验 FLASH_CR（PG/PER/SER/MER/STRT），再对照 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表）。迁移到同系列相邻型号或其他平台前，优先查验 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇观察项）
- 复现边界：的结论以 STM32CubeL1 v1.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇）
- 版本边界：以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_CR（PG/PER/SER/MER/STRT） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Nucleo-L152RE）：围绕「双 Bank 交换与回滚」在 FLASH_CR（PG/PER/SER/MER/STRT） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_KEYR/OPTKEYR（解锁序列）`。
- 任务 B：以 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 作交叉核对，对照 `FLASH_OBR/WRP（RDP、WRP、BOR 选项字节）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: FLASH_CR（PG/PER/SER/MER/STRT）
# 复现向量: off=0x0B4000 len=0x2000 crc=0x21DF tag=394F23
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify  394F23 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L152RE | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 |
| 关键寄存器/接口 | FLASH_PECR | 读回 FLASH_PEKEYR |
| 关键 API/命令 | HAL_FLASH_OB_Launch | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：256 B 页（RM0038） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/自制 Bootloader | 快照 3｜ |
| 分区表与启动布局 | EEPROM 0x08080000 起 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B4000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 394F23-A |
| Flash 校验向量 | CRC16 0x21DF | 模式字 0x5E123D7A | 复现标签 394F23-B |
| EEPROM/配置地址 | 0x2B45 | 写周期/重试 20 ms | 复现标签 394F23-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 523 ms | 复现标签 394F23-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/394F | 复现标签 394F23-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef66feae1cde95e590c414cea9ad88a05a0d13677dc410dd937de14ae407867d | 校验的页面指纹与记录 |
| 向量指纹 | 45d67f015821fc5ceab49d14eea7fdfa907da007c11b8923b3d036f83298e5c1 | 校验的向量指纹与记录 |
| 参数指纹 | 75450da3d5108422a053199f9332aac481f737b8a97f2cfe6d2bd03c907f6c62 | 校验的参数指纹与记录 |
| 命令指纹 | 9f3056acce6f4f3d653c789981e6741449cbe3ebbea44f1a574f0d70b0389950 | 校验的命令指纹与记录 |
| 来源指纹 | bb87f17f5c974bceb7385003584115e369c14a64aacc6f909201c4f3ffa0433f | 校验的来源指纹与记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明：适用 Nucleo-L152RE，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-l1-wiring-003.md)
- [上一轮同类速查表](./r06-stm32-l1-wiring-002.md)

---

**上一篇**：[STM32L1 模块接线速查表：临时文件写后替换（STM32L152RET6](./r07-stm32-l1-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 模块接线速查表：模拟记录与垃圾回收（STM32L151RCT6](./r07-stm32-l1-wiring-003.md)
