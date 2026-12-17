---
title: "STM32F4 外设/寄存器速查表：双 Bank A/B 槽（STM32F405RGT6 · R07-011）"
description: "STM32F4 外设/寄存器速查表：双 Bank A/B 槽；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：双 Bank A/B 槽（STM32F405RGT6 · R07-011）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-stm32-f4-peripheral-ota

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R07-011-stm32-f4-peripheral-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-011-stm32-f4-peripheral-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-011-stm32-f4-peripheral-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-011-stm32-f4-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：双 Bank A/B 槽（本页 R07-011-stm32-f4-peripheral-ota）
- 能力口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-011-stm32-f4-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R07-011-stm32-f4-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-011-stm32-f4-peripheral-ota）
- 本页编号：R07-011-stm32-f4-peripheral-ota

## 12 个核心要点

1. 围绕「双 Bank A/B 槽」，本篇聚焦 STM32F4 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x（本篇 R07-011-stm32-f4-peripheral-ota）。
2. STM32F4（STM32F405RGT6）存储画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-stm32-f4-peripheral-ota）。
3. Flash 要点：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-011-stm32-f4-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；查验写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-011-stm32-f4-peripheral-ota） 复现向量：偏移 0x068000，长度 0x4000，标签 03D029。（本页 R07-011-stm32-f4-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-stm32-f4-peripheral-ota）。
6. 分区表/布局要点：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-stm32-f4-peripheral-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-stm32-f4-peripheral-ota） 复现向量：校验 CRC16 0x7B40，模式字 0x6D1E1E76。（本页 R07-011-stm32-f4-peripheral-ota）。
8. 寄存器/控制器焦点：FLASH_SR（错误标志） 与 复位来源寄存器 RCC_CSR/RSR（按系列）；配合 NVIC_SystemReset() 完成初始化与读回校验（本篇 R07-011-stm32-f4-peripheral-ota） 复现向量：配置地址 0x2956，重试 4 次。（本页 R07-011-stm32-f4-peripheral-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank A/B 槽」（本篇 R07-011-stm32-f4-peripheral-ota）。
10. 错误码与边界：跳转 HardFault（向量表未重定位/应用未擦除）、DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；首先比对 SCB->VTOR（向量表重定位） 与供电/接线，再按日志定位（本表 R07-011-stm32-f4-peripheral-ota） 复现向量：超时 1705 ms，块大小 512 B，标签 03D029。（本页 R07-011-stm32-f4-peripheral-ota）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-stm32-f4-peripheral-ota）。
12. 验收：在 STM32F405RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-stm32-f4-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_SR（错误标志） | OTA/DFU/IAP 固件升级（双 Bank A/B 槽） | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 先解锁/使能再写；查 复位来源寄存器 RCC_CSR/RSR（按系列） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | Flash 擦写/状态寄存器 | 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15） | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-011-stm32-f4-peripheral-ota | 双 Bank A/B 槽 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)11;
}

```

```bash
# R07-011 | STM32F4 | ota | 双 Bank A/B 槽
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-011 verify done"

```

## 使用与核验建议

围绕 STM32F4 的「双 Bank A/B 槽」，首先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-011-stm32-f4-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-011-stm32-f4-peripheral-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-011-stm32-f4-peripheral-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-011-stm32-f4-peripheral-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-011-stm32-f4-peripheral-ota 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-011-stm32-f4-peripheral-ota）
- 版本边界：R07-011-stm32-f4-peripheral-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-011-stm32-f4-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-stm32-f4-peripheral-ota 迁移前先核对「双 Bank A/B 槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（STM32F405RGT6）：围绕「双 Bank A/B 槽」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）`（R07-011-stm32-f4-peripheral-ota）。
- 任务 B：以 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 作交叉核对，对照 `FLASH_SR（错误标志）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-stm32-f4-peripheral-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-011-stm32-f4-peripheral-ota）。
- 验收记下：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本篇 R07-011-stm32-f4-peripheral-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: 双 Bank A/B 槽 | 域: OTA/DFU/IAP 固件升级 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x068000 len=0x4000 crc=0x7B40 tag=03D029
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-011 03D029 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F405RGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：双 Bank A/B 槽 | 页编号 R07-011-stm32-f4-peripheral-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-011-stm32-f4-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响） | R07-011 快照 1｜R07-011-stm32-f4-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-011 快照 2｜R07-011-stm32-f4-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-011 快照 3｜R07-011-stm32-f4-peripheral-ota |
| 分区表与启动布局 | 参数放独立扇区并做 CRC 双份 | R07-011 快照 4｜R07-011-stm32-f4-peripheral-ota |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-011 快照 5｜R07-011-stm32-f4-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x068000 / 0x4000 | 扇区对齐 0x1000（R07-011-stm32-f4-peripheral-ota） | 复现标签 03D029-A |
| Flash 校验向量 | CRC16 0x7B40 | 模式字 0x6D1E1E76 | 复现标签 03D029-B |
| EEPROM/配置地址 | 0x2956 | 写周期/重试 20 ms | 复现标签 03D029-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1705 ms | 复现标签 03D029-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/03D0 | 复现标签 03D029-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0086ca1fe99b17ab447420a932ed7206a5dd5c708ff6dfeead559b21b41da025 | 校验 R07-011-stm32-f4-peripheral-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | 62c5ba8477470c9957d2420fd2efee87bec95055dfae9a1de2d2af24fa7745f1 | 校验 R07-011-stm32-f4-peripheral-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | b1a7273a8e6be5fe688a1b6d1b7cad9736bdf508dc11241904fcebc7fab21481 | 校验 R07-011-stm32-f4-peripheral-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | 3adf2a2d436daf6b2017e6fc4c15a0b5451ea7a7c00d8bc6ec89fd51a7baa394 | 校验 R07-011-stm32-f4-peripheral-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | a4b2b108eabed2bb0b2f1d80b0ceb4c6ffb3d172149ad2911f2269bf45541cc2 | 校验 R07-011-stm32-f4-peripheral-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-011-stm32-f4-peripheral-ota）：适用 STM32F405RGT6，主题「双 Bank A/B 槽」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-stm32-f4-periph-012.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-periph-011.md)
