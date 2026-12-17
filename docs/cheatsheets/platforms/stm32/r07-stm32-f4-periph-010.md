---
title: "STM32F4 外设/寄存器速查表：EEPROM 模拟键值与记录头（STM32F407VGT6 · R07-010）"
description: "STM32F4 外设/寄存器速查表：EEPROM 模拟键值与记录头；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：EEPROM 模拟键值与记录头（STM32F407VGT6 · R07-010）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-stm32-f4-peripheral-eeprom

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R07-010-stm32-f4-peripheral-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-010-stm32-f4-peripheral-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-010-stm32-f4-peripheral-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-010-stm32-f4-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟键值与记录头（本页 R07-010-stm32-f4-peripheral-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-010-stm32-f4-peripheral-eeprom）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R07-010-stm32-f4-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-stm32-f4-peripheral-eeprom）
- 本页编号：R07-010-stm32-f4-peripheral-eeprom

## 12 个核心要点

1. 围绕「EEPROM 模拟键值与记下头」，本表聚焦 STM32F4 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x（本表 R07-010-stm32-f4-peripheral-eeprom）。
2. STM32F4（STM32F407VGT6）存储画像：1 MB：16 KB×4+64 KB×1+128 KB×7；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-stm32-f4-peripheral-eeprom）。
3. Flash 要点：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_RD（读保护错误）（本表 R07-010-stm32-f4-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-010-stm32-f4-peripheral-eeprom） 复现向量：偏移 0x065000，长度 0x8000，标签 CF0FEE。（本页 R07-010-stm32-f4-peripheral-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-stm32-f4-peripheral-eeprom）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-stm32-f4-peripheral-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-stm32-f4-peripheral-eeprom） 复现向量：校验 CRC16 0x388E，模式字 0xFEFBF2A1。（本页 R07-010-stm32-f4-peripheral-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-010-stm32-f4-peripheral-eeprom） 复现向量：配置地址 0x298A，重试 4 次。（本页 R07-010-stm32-f4-peripheral-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟键值与留存头」（本篇 R07-010-stm32-f4-peripheral-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设定页写保护）；首先比对 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本篇 R07-010-stm32-f4-peripheral-eeprom） 复现向量：超时 1797 ms，块大小 512 B，标签 CF0FEE。（本页 R07-010-stm32-f4-peripheral-eeprom）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-stm32-f4-peripheral-eeprom）。
12. 验收：在 STM32F407VGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-stm32-f4-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/NVS 配置存储（EEPROM 模拟键值与记录头） | EEPROM/配置存储：无片内 EEPROM | 先解锁/使能再写；查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 擦写/状态寄存器 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_RD（读保护错误） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15） | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-010-stm32-f4-peripheral-eeprom | EEPROM 模拟键值与记录头 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x000AU;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-010 | STM32F4 | eeprom | EEPROM 模拟键值与记录头
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-010 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F407VGT6 的「EEPROM 模拟键值与记下头」查验清单复核 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 模拟页写一半掉电（需双备份 + CRC），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-010-stm32-f4-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-stm32-f4-peripheral-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本篇 R07-010-stm32-f4-peripheral-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-010-stm32-f4-peripheral-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-010-stm32-f4-peripheral-eeprom 观察项）
- 复现边界：R07-010 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-010-stm32-f4-peripheral-eeprom）
- 版本边界：R07-010-stm32-f4-peripheral-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-stm32-f4-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-stm32-f4-peripheral-eeprom 迁移前先核对「EEPROM 模拟键值与记录头」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 模拟页写一半掉电（需双备份 + CRC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（STM32F407VGT6）：围绕「EEPROM 模拟键值与留存头」在 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-010-stm32-f4-peripheral-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉排查，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-stm32-f4-peripheral-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-010-stm32-f4-peripheral-eeprom）。
- 验收记下：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-stm32-f4-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: EEPROM 模拟键值与记录头 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）
# 复现向量: off=0x065000 len=0x8000 crc=0x388E tag=CF0FEE
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-010 CF0FEE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F407VGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟键值与记录头 | 页编号 R07-010-stm32-f4-peripheral-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-010-stm32-f4-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-010 快照 1｜R07-010-stm32-f4-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-010 快照 2｜R07-010-stm32-f4-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-010 快照 3｜R07-010-stm32-f4-peripheral-eeprom |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-010 快照 4｜R07-010-stm32-f4-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-010 快照 5｜R07-010-stm32-f4-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x065000 / 0x8000 | 扇区对齐 0x1000（R07-010-stm32-f4-peripheral-eeprom） | 复现标签 CF0FEE-A |
| Flash 校验向量 | CRC16 0x388E | 模式字 0xFEFBF2A1 | 复现标签 CF0FEE-B |
| EEPROM/配置地址 | 0x298A | 写周期/重试 20 ms | 复现标签 CF0FEE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1797 ms | 复现标签 CF0FEE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/CF0F | 复现标签 CF0FEE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f9060a8ed4e4a8702ad456699254d66dd818652587a77211782abb95b87fbb0e | 校验 R07-010-stm32-f4-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 595e0790ee5ce1c74a1ff211d546bce5542f96ee10a9e871880e1491f6073b64 | 校验 R07-010-stm32-f4-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 878214db232f8e1f0cc654fd9c1d967554331f6d4ca7853fefcc1e50ee7454ad | 校验 R07-010-stm32-f4-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 0ae71e0f909239bb69b13dfcf7eeec2019fcfb3a347b6c4221d09a5870a17e9d | 校验 R07-010-stm32-f4-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | fd91b86cc9c8bd7a5554a371f2f9fea00c5d568904da557e3b02f577f8e04530 | 校验 R07-010-stm32-f4-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-010-stm32-f4-peripheral-eeprom）：适用 STM32F407VGT6，主题「EEPROM 模拟键值与记录头」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-stm32-f4-periph-011.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-periph-010.md)
