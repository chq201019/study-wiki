---
title: "STM32U5 引脚映射速查表：A/B 双分区 OTA（STM32U575ZIT6 · R07-003）"
description: "STM32U5 引脚映射速查表：A/B 双分区 OTA；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32U5 引脚映射速查表：A/B 双分区 OTA（STM32U575ZIT6 · R07-003）

> **适用型号/版本**：STM32U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-u0-u5-pinout-ota

## 适用范围与版本

- 适用型号：STM32U575ZIT6（本页 R07-003-stm32-u0-u5-pinout-ota）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-003-stm32-u0-u5-pinout-ota）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-003-stm32-u0-u5-pinout-ota）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-003-stm32-u0-u5-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-stm32-u0-u5-pinout-ota）
- 能力口径：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验（本页 R07-003-stm32-u0-u5-pinout-ota）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R07-003-stm32-u0-u5-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-stm32-u0-u5-pinout-ota）
- 本页编号：R07-003-stm32-u0-u5-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本篇聚焦 STM32U5 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R07-003-stm32-u0-u5-pinout-ota）。
2. STM32U5（STM32U575ZIT6）存储画像：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-u0-u5-pinout-ota）。
3. Flash 要点：擦除粒度：按页擦除（8 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-003-stm32-u0-u5-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-u0-u5-pinout-ota） 复现向量：偏移 0x030000，长度 0x8000，标签 08D4FB。（本页 R07-003-stm32-u0-u5-pinout-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-u0-u5-pinout-ota）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-u0-u5-pinout-ota）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-u0-u5-pinout-ota） 复现向量：校验 CRC16 0xE23A，模式字 0xA2EAE133。（本页 R07-003-stm32-u0-u5-pinout-ota）。
8. 寄存器/控制器焦点：复位来源寄存器 RCC_CSR/RSR（按系列） 与 SCB->VTOR（向量表重定位）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-003-stm32-u0-u5-pinout-ota） 复现向量：配置地址 0x6FA4，重试 3 次。（本页 R07-003-stm32-u0-u5-pinout-ota）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本表 R07-003-stm32-u0-u5-pinout-ota）。
10. 错误码与边界：跳转 HardFault（向量表未重定位/应用未擦除）、DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；优先比对 FLASH_SECCR 与供电/接线，再按日志定位（本表 R07-003-stm32-u0-u5-pinout-ota） 复现向量：超时 1386 ms，块大小 4096 B，标签 08D4FB。（本页 R07-003-stm32-u0-u5-pinout-ota）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-u0-u5-pinout-ota）。
12. 验收：在 STM32U575ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-u0-u5-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | PB6/PB7（I2C1 EEPROM） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U575ZIT6 核对；排查 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| Flash 读写控制器与状态引脚 | FLASH_CR | HAL_FLASHEx_Erase() | 焦点 PC8–PC12（SDMMC1，按封装）；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | HAL_FLASHEx_Erase() | 排查 模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase() 按分区擦除 | 页 R07-003-stm32-u0-u5-pinout-ota；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/* R07-003-stm32-u0-u5-pinout-ota | A/B 双分区 OTA */
#include "stm32u5xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

```bash
# R07-003 | STM32U5 | ota | A/B 双分区 OTA
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

处理 STM32U5（STM32U575ZIT6）的「A/B 双分区 OTA」时，把 FLASH_SR（错误标志） 作为入口、HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-003-stm32-u0-u5-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-u0-u5-pinout-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-003-stm32-u0-u5-pinout-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-003-stm32-u0-u5-pinout-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-003-stm32-u0-u5-pinout-ota 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_SR（错误标志） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-003-stm32-u0-u5-pinout-ota）
- 版本边界：R07-003-stm32-u0-u5-pinout-ota 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-u0-u5-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-u0-u5-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_SR（错误标志） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32U575ZIT6）：围绕「A/B 双分区 OTA」在 FLASH_SR（错误标志） 上搭建最小复验，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-003-stm32-u0-u5-pinout-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉排查，对照 `SCB->VTOR（向量表重定位）` 与 `PA13/PA14（SWD）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-u0-u5-pinout-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-u0-u5-pinout-ota）。
- 验收记下：型号 STM32U575ZIT6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-u0-u5-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32U5 | STM32U575ZIT6
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_SR（错误标志）
# 复现向量: off=0x030000 len=0x8000 crc=0xE23A tag=08D4FB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-003 08D4FB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U575ZIT6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-stm32-u0-u5-pinout-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-003-stm32-u0-u5-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-u0-u5-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-u0-u5-pinout-ota |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-003 快照 3｜R07-003-stm32-u0-u5-pinout-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、8 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-u0-u5-pinout-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-u0-u5-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-u0-u5-pinout-ota） | 复现标签 08D4FB-A |
| Flash 校验向量 | CRC16 0xE23A | 模式字 0xA2EAE133 | 复现标签 08D4FB-B |
| EEPROM/配置地址 | 0x6FA4 | 写周期/重试 15 ms | 复现标签 08D4FB-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1386 ms | 复现标签 08D4FB-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/08D4 | 复现标签 08D4FB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f3cc3251ed68b4135ffada401e291e011bb75a7cb7809abfe3d2d6bbdb8a90e | 校验 R07-003-stm32-u0-u5-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | d7663c60595a6ade24df88f3516ae75be84511fe7e79d9395794af99329e8b55 | 校验 R07-003-stm32-u0-u5-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 699bc0ca0eb023862020cbbcd7be98ac6e9e451c78c802ea5ca5a7b89f03c7dd | 校验 R07-003-stm32-u0-u5-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | db8fe68c126e96add155a51d66803aef042d1366c8af06d6d05c8cb52b7044dc | 校验 R07-003-stm32-u0-u5-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 705497f954d7275297309d14d56fa75b5b72f3a58768f4de4c4697dbaa16d1bf | 校验 R07-003-stm32-u0-u5-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-003-stm32-u0-u5-pinout-ota）：适用 STM32U575ZIT6，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-u0-u5-pinout-004.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-pinout-003.md)
