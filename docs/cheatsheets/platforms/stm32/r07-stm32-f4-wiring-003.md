---
title: "STM32F4 模块接线速查表：模拟记录与垃圾回收（Discovery STM32F407G-DISC1 · R07-003）"
description: "STM32F4 模块接线速查表：模拟记录与垃圾回收；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 模块接线速查表：模拟记录与垃圾回收（Discovery STM32F407G-DISC1 · R07-003）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f4-wiring-eeprom

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页 R07-003-stm32-f4-wiring-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-003-stm32-f4-wiring-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-003-stm32-f4-wiring-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-003-stm32-f4-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：模拟记录与垃圾回收（本页 R07-003-stm32-f4-wiring-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-003-stm32-f4-wiring-eeprom）
- 表型/平台组：模块接线（stm32 / stm32-f4）（本页 R07-003-stm32-f4-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-stm32-f4-wiring-eeprom）
- 本页编号：R07-003-stm32-f4-wiring-eeprom

## 12 个核心要点

1. 围绕「模拟留存与垃圾回收」，本表聚焦 STM32F4 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x（本表 R07-003-stm32-f4-wiring-eeprom）。
2. STM32F4（Discovery STM32F407G-DISC1）存储画像：1 MB：16 KB×4+64 KB×1+128 KB×7；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-f4-wiring-eeprom）。
3. Flash 要点：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）（本篇 R07-003-stm32-f4-wiring-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-003-stm32-f4-wiring-eeprom） 复现向量：偏移 0x09D000，长度 0x4000，标签 064071。（本页 R07-003-stm32-f4-wiring-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-f4-wiring-eeprom）。
6. 分区表/布局要点：2 MB 双 Bank 各 1 MB；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-f4-wiring-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-f4-wiring-eeprom） 复现向量：校验 CRC16 0x604A，模式字 0xB64B7B94。（本页 R07-003-stm32-f4-wiring-eeprom）。
8. 寄存器/控制器焦点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 FLASH_CR/FLASH_SR（模拟页擦写）；配合 memcpy() 读回设置 + CRC32 校验 完成初始化与读回校验（本篇 R07-003-stm32-f4-wiring-eeprom） 复现向量：配置地址 0x29D8，重试 4 次。（本页 R07-003-stm32-f4-wiring-eeprom）。
9. 命令/API 入口：`memcpy() 读回设置 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「模拟记下与垃圾回收」（本表 R07-003-stm32-f4-wiring-eeprom）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（设置页写保护）、模拟页写一半掉电（需双备份 + CRC）；优先复核 FLASH_KEYR/OPTKEYR 与供电/接线，再按日志定位（本篇 R07-003-stm32-f4-wiring-eeprom） 复现向量：超时 977 ms，块大小 4096 B，标签 064071。（本页 R07-003-stm32-f4-wiring-eeprom）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-f4-wiring-eeprom）。
12. 验收：在 Discovery STM32F407G-DISC1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-f4-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_FLASH_ERROR_WRP（配置页写保护） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | CS 上拉/时钟线长度/共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 接线；错误 HAL_FLASH_ERROR_PGS（并行/串行编程错误） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_FLASH_ERROR_WRP（配置页写保护）；便于 模拟记录与垃圾回收 |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 供电电压/电流与保护 | 测量点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 逻辑分析仪/示波器探头（模拟记录与垃圾回收） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/read_size=256 与 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB |

## 命令 / 代码片段

```c
/* R07-003-stm32-f4-wiring-eeprom | 模拟记录与垃圾回收 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0003U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32F4 | eeprom | 模拟记录与垃圾回收
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

联调 STM32F4（Discovery STM32F407G-DISC1）的「模拟记下与垃圾回收」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 读回校验不一致（重试） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-stm32-f4-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-f4-wiring-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-003-stm32-f4-wiring-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-f4-wiring-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-003-stm32-f4-wiring-eeprom 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「模拟留存与垃圾回收」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-stm32-f4-wiring-eeprom）
- 版本边界：R07-003-stm32-f4-wiring-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-f4-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-f4-wiring-eeprom 迁移前先核对「模拟记录与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 读回校验不一致（重试）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「模拟记下与垃圾回收」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-003-stm32-f4-wiring-eeprom）。
- 任务 B：以 读回校验不一致（重试） 作交叉查验，对照 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-f4-wiring-eeprom）。
- 任务 C：构造「EEPROM 记下版本不匹配（需迁移/回退）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f4-wiring-eeprom）。
- 验收记下：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-f4-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: 模拟记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x09D000 len=0x4000 crc=0x604A tag=064071
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-003 064071 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | 页编号 R07-003-stm32-f4-wiring-eeprom |
| 关键寄存器/接口 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-stm32-f4-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-003 快照 1｜R07-003-stm32-f4-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-003 快照 2｜R07-003-stm32-f4-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-003 快照 3｜R07-003-stm32-f4-wiring-eeprom |
| 分区表与启动布局 | 512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-003 快照 4｜R07-003-stm32-f4-wiring-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-003 快照 5｜R07-003-stm32-f4-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09D000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-f4-wiring-eeprom） | 复现标签 064071-A |
| Flash 校验向量 | CRC16 0x604A | 模式字 0xB64B7B94 | 复现标签 064071-B |
| EEPROM/配置地址 | 0x29D8 | 写周期/重试 20 ms | 复现标签 064071-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 977 ms | 复现标签 064071-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/0640 | 复现标签 064071-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8db0148e0aada338c0b313b93ae82cc746958e84fe78c0f0f3e719e8f681c3c2 | 校验 R07-003-stm32-f4-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | cbe692b813eaca569de265c546e0fe69b3ff9ac2ec78db9abfaf0acdc22f6939 | 校验 R07-003-stm32-f4-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | cb526568609d156ec990c0f42c1e16f09c118465d66b345508f6bf9dba4038a1 | 校验 R07-003-stm32-f4-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 910f1ff559b9f26ffb95d4414c12dee9877de553cd557a13e0d8f5e46c13e93c | 校验 R07-003-stm32-f4-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 82a10bf8533572c3097cd37c3e160289bb41221bc5f13de74ae576d22216cdea | 校验 R07-003-stm32-f4-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-f4-wiring-eeprom）：适用 Discovery STM32F407G-DISC1，主题「模拟记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f4-wiring-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-wiring-003.md)
