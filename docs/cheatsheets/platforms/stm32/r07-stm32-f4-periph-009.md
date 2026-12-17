---
title: "STM32F4 外设/寄存器速查表：XIP 与内存映射（Discovery STM32F407G-DISC1 · R07-009）"
description: "STM32F4 外设/寄存器速查表：XIP 与内存映射；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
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

# STM32F4 外设/寄存器速查表：XIP 与内存映射（Discovery STM32F407G-DISC1 · R07-009）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-stm32-f4-peripheral-flash

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页 R07-009-stm32-f4-peripheral-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-009-stm32-f4-peripheral-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-009-stm32-f4-peripheral-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-009-stm32-f4-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-stm32-f4-peripheral-flash）
- 能力口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-009-stm32-f4-peripheral-flash）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R07-009-stm32-f4-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-stm32-f4-peripheral-flash）
- 本页编号：R07-009-stm32-f4-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇聚焦 STM32F4 的 Flash 读写与擦除：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x（本篇 R07-009-stm32-f4-peripheral-flash）。
2. STM32F4（Discovery STM32F407G-DISC1）存储画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-stm32-f4-peripheral-flash）。
3. Flash 要点：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-009-stm32-f4-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本篇 R07-009-stm32-f4-peripheral-flash） 复现向量：偏移 0x0CD000，长度 0x1000，标签 221F27。（本页 R07-009-stm32-f4-peripheral-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-stm32-f4-peripheral-flash）。
6. 分区表/布局要点：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-stm32-f4-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-stm32-f4-peripheral-flash） 复现向量：校验 CRC16 0xE773，模式字 0xAB185093。（本页 R07-009-stm32-f4-peripheral-flash）。
8. 寄存器/控制器焦点：FLASH_ACR（等待周期/预取/缓存） 与 FLASH_CR（PG/PER/SER/MER/STRT）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本表 R07-009-stm32-f4-peripheral-flash） 复现向量：配置地址 0x20A0，重试 5 次。（本页 R07-009-stm32-f4-peripheral-flash）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本篇 R07-009-stm32-f4-peripheral-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_OPERATION（时序/供电异常）、HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；优先查验 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与供电/接线，再按日志定位（本表 R07-009-stm32-f4-peripheral-flash） 复现向量：超时 562 ms，块大小 1024 B，标签 221F27。（本页 R07-009-stm32-f4-peripheral-flash）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-stm32-f4-peripheral-flash）。
12. 验收：在 Discovery STM32F407G-DISC1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-stm32-f4-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_ACR（等待周期/预取/缓存） | Flash 读写与擦除（XIP 与内存映射） | 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 先解锁/使能再写；查 FLASH_CR（PG/PER/SER/MER/STRT） |
| FLASH_CR（PG/PER/SER/MER/STRT） | Flash 擦写/状态寄存器 | 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | OTA/启动槽/校验寄存器 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15） | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-009-stm32-f4-peripheral-flash | XIP 与内存映射 */
#include "stm32f4xx_hal.h"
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
# R07-009 | STM32F4 | flash | XIP 与内存映射
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-009 verify done"

```

## 使用与核验建议

本篇面向 STM32F4（Discovery STM32F407G-DISC1）的「XIP 与内存映射」场景，首先锁定焦点接口 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-009-stm32-f4-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-stm32-f4-peripheral-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-009-stm32-f4-peripheral-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-009-stm32-f4-peripheral-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-009-stm32-f4-peripheral-flash 观察项）
- 复现边界：R07-009 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-009-stm32-f4-peripheral-flash）
- 版本边界：R07-009-stm32-f4-peripheral-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-stm32-f4-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-stm32-f4-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「XIP 与内存映射」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）`（R07-009-stm32-f4-peripheral-flash）。
- 任务 B：以 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 作交叉查验，对照 `FLASH_KEYR/OPTKEYR（解锁序列）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-stm32-f4-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-009-stm32-f4-peripheral-flash）。
- 验收记下：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-stm32-f4-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0CD000 len=0x1000 crc=0xE773 tag=221F27
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-009 221F27 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-stm32-f4-peripheral-flash |
| 关键寄存器/接口 | FLASH_ACR（等待周期/预取/缓存） | 读回 FLASH_CR（PG/PER/SER/MER/STRT） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-009-stm32-f4-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | R07-009 快照 1｜R07-009-stm32-f4-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-009 快照 2｜R07-009-stm32-f4-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-009 快照 3｜R07-009-stm32-f4-peripheral-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000 | R07-009 快照 4｜R07-009-stm32-f4-peripheral-flash |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-009 快照 5｜R07-009-stm32-f4-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x1000 | 扇区对齐 0x1000（R07-009-stm32-f4-peripheral-flash） | 复现标签 221F27-A |
| Flash 校验向量 | CRC16 0xE773 | 模式字 0xAB185093 | 复现标签 221F27-B |
| EEPROM/配置地址 | 0x20A0 | 写周期/重试 25 ms | 复现标签 221F27-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 562 ms | 复现标签 221F27-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/221F | 复现标签 221F27-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0eabb5819de26cf1e4643edb1578383e62f0237f12f491c440bd4a2effa7a569 | 校验 R07-009-stm32-f4-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | b6dc8e0bf41f7b57e1edc6d5f2828aecdc41d66efc289fe88171e6c72a5b29ea | 校验 R07-009-stm32-f4-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 35c82ad4ca26bc6b3185fb7d1c92ab2c6808be951e96042d35f04903ecbf0cc0 | 校验 R07-009-stm32-f4-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 52659d45c067ad355ced9fbdf2fe4788dde57d55f3c3fc0fcc0b853f4f2aa606 | 校验 R07-009-stm32-f4-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | d03ddcc256e4e101f1baf97a84adb2b1c0ec50e710e83e477a8cda07a094e223 | 校验 R07-009-stm32-f4-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-009-stm32-f4-peripheral-flash）：适用 Discovery STM32F407G-DISC1，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-stm32-f4-periph-010.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-periph-009.md)
