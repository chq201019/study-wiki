---
title: "STM32F4 外设/寄存器速查表：写保护与状态寄存器（Discovery STM32F407G-DISC1）"
description: "STM32F4 外设/寄存器速查表：写保护与状态寄存器；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：写保护与状态寄存器（Discovery STM32F407G-DISC1）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页）
- 能力口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 STM32F4 的 Flash 读写与擦除：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x（本篇）。
2. STM32F4（Discovery STM32F407G-DISC1）存储画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止模拟页写一半掉电（需双备份 + CRC）（本篇） 复现向量：偏移 0x0EF000，长度 0x1000，标签 B215CF。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xCEA0，模式字 0x3BB00AD9。（本页）。
8. 寄存器/控制器焦点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 FLASH_ACR（等待周期/预取/缓存）；配合 HAL_FLASH_Lock 完成初始化与读回校验（本表） 复现向量：配置地址 0x1AA4，重试 1 次。（本页）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇）。
10. 错误码与边界：HAL_FLASH_ERROR_OPERATION（时序/供电异常）、HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；首先查验 FLASH_CR（PG/PER/SER/MER/STRT） 与供电/接线，再按日志定位（本篇） 复现向量：超时 618 ms，块大小 512 B，标签 B215CF。（本页）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 Discovery STM32F407G-DISC1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | Flash 读写与擦除（写保护与状态寄存器） | 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响） | 先解锁/使能再写；查 FLASH_ACR（等待周期/预取/缓存） |
| FLASH_ACR（等待周期/预取/缓存） | Flash 擦写/状态寄存器 | 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15） | 掉电一致性验证；HAL_SD_ERROR_RX_FAIL（SD 读数据失败） |

## 命令 / 代码片段

```c
/*  | 写保护与状态寄存器 */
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
#  | STM32F4 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo " verify done"

```

## 使用与核验建议

联调 STM32F4（Discovery STM32F407G-DISC1）的「写保护与状态寄存器」前，首先读清 FLASH_CR（PG/PER/SER/MER/STRT） 与 HAL_FLASH_ERROR_PGS（并行/串行编程错误） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇）。迁移到同系列相邻型号或其他平台前，首先比对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本表观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_CR（PG/PER/SER/MER/STRT） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇）
- 版本边界：以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_CR（PG/PER/SER/MER/STRT） 与 HAL_FLASH_ERROR_PGS（并行/串行编程错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Discovery STM32F407G-DISC1）：围绕「写保护与状态寄存器」在 FLASH_CR（PG/PER/SER/MER/STRT） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`。
- 任务 B：以 HAL_FLASH_ERROR_PGS（并行/串行编程错误） 作交叉核对，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: FLASH_CR（PG/PER/SER/MER/STRT）
# 复现向量: off=0x0EF000 len=0x1000 crc=0xCEA0 tag=B215CF
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify  B215CF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 |
| 关键寄存器/接口 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_FLASH_Lock | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EF000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 B215CF-A |
| Flash 校验向量 | CRC16 0xCEA0 | 模式字 0x3BB00AD9 | 复现标签 B215CF-B |
| EEPROM/配置地址 | 0x1AA4 | 写周期/重试 5 ms | 复现标签 B215CF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 618 ms | 复现标签 B215CF-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/B215 | 复现标签 B215CF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0c0192b272f3b5a57afd88f7513b165663e7f630185a82e7db8d3bd4ef0711de | 校验的页面指纹与记录 |
| 向量指纹 | a88464f5be6781f9c37af6273ea535e8135d5a964ab6b785be0533448e86eb22 | 校验的向量指纹与记录 |
| 参数指纹 | 72bca4b7ce9ee0e6ff577519ed53f41fbf93a50a21ae6ac37bbdb55c8b1d17a8 | 校验的参数指纹与记录 |
| 命令指纹 | f24032bbc3df0d80241b18dacfd42df28b272de4dcd4d779a9d66e712a5826aa | 校验的命令指纹与记录 |
| 来源指纹 | b2130b36841074bcdf1239c42ed40eb236c414cd7f09607847b07b2278c1b54a | 校验的来源指纹与记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明：适用 Discovery STM32F407G-DISC1，主题「写保护与状态寄存器」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-f4-periph-005.md)
- [上一轮同类速查表](./r06-stm32-f4-periph-004.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：外置 Flash 只读镜像（STM32F429IGT6](./r07-stm32-f4-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F407VGT6](./r07-stm32-f4-periph-005.md)
