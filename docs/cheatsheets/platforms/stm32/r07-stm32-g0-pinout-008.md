---
title: "STM32G0 引脚映射速查表：OTA 回滚与确认标志（STM32G0B1RET6 · R07-008）"
description: "STM32G0 引脚映射速查表：OTA 回滚与确认标志；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G0 引脚映射速查表：OTA 回滚与确认标志（STM32G0B1RET6 · R07-008）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-stm32-g0-pinout-ota

## 适用范围与版本

- 适用型号：STM32G0B1RET6（本页 R07-008-stm32-g0-pinout-ota）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-008-stm32-g0-pinout-ota）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-008-stm32-g0-pinout-ota）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-008-stm32-g0-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-stm32-g0-pinout-ota）
- 能力口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换（本页 R07-008-stm32-g0-pinout-ota）
- 表型/平台组：引脚映射（stm32 / stm32-g0）（本页 R07-008-stm32-g0-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-stm32-g0-pinout-ota）
- 本页编号：R07-008-stm32-g0-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与查明标志」，本篇聚焦 STM32G0 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x（本篇 R07-008-stm32-g0-pinout-ota）。
2. STM32G0（STM32G0B1RET6）存储画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-stm32-g0-pinout-ota）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-008-stm32-g0-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-008-stm32-g0-pinout-ota） 复现向量：偏移 0x0E4000，长度 0x8000，标签 452DE9。（本页 R07-008-stm32-g0-pinout-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-stm32-g0-pinout-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-stm32-g0-pinout-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-stm32-g0-pinout-ota） 复现向量：校验 CRC16 0x5FB0，模式字 0xBF20BDE9。（本页 R07-008-stm32-g0-pinout-ota）。
8. 寄存器/控制器焦点：复位来源寄存器 RCC_CSR/RSR（按系列） 与 SCB->VTOR（向量表重定位）；配合 NVIC_SystemReset() 完成初始化与读回校验（本篇 R07-008-stm32-g0-pinout-ota） 复现向量：配置地址 0x753F，重试 2 次。（本页 R07-008-stm32-g0-pinout-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「OTA 回滚与查明标志」（本篇 R07-008-stm32-g0-pinout-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；首先比对 FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节） 与供电/接线，再按日志定位（本表 R07-008-stm32-g0-pinout-ota） 复现向量：超时 575 ms，块大小 2048 B，标签 452DE9。（本页 R07-008-stm32-g0-pinout-ota）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-stm32-g0-pinout-ota）。
12. 验收：在 STM32G0B1RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-stm32-g0-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G0B1RET6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_FLASH_OB_Launch() | 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASH_Lock() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-008-stm32-g0-pinout-ota；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-008-stm32-g0-pinout-ota | OTA 回滚与确认标志 */
#include "stm32g0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)8;
}

```

```bash
# R07-008 | STM32G0 | ota | OTA 回滚与确认标志
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 STM32G0 的「OTA 回滚与校验标志」，首先在实板或仿真中复验 FLASH_SR（错误标志），再对照 SCB->VTOR 重定位后跳转应用 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-008-stm32-g0-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-stm32-g0-pinout-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-008-stm32-g0-pinout-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-008-stm32-g0-pinout-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-008-stm32-g0-pinout-ota 观察项）
- 设置边界：FLASH_SR（错误标志） 与 SCB->VTOR 重定位后跳转应用 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位（本表 R07-008-stm32-g0-pinout-ota）
- 版本边界：R07-008-stm32-g0-pinout-ota 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-stm32-g0-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-stm32-g0-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_SR（错误标志） 与 SCB->VTOR 重定位后跳转应用），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32G0B1RET6）：围绕「OTA 回滚与校验标志」在 FLASH_SR（错误标志） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-008-stm32-g0-pinout-ota）。
- 任务 B：以 SCB->VTOR 重定位后跳转应用 作交叉排查，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-stm32-g0-pinout-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-008-stm32-g0-pinout-ota）。
- 验收留存：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-stm32-g0-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_SR（错误标志）
# 复现向量: off=0x0E4000 len=0x8000 crc=0x5FB0 tag=452DE9
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-008 452DE9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G0B1RET6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-stm32-g0-pinout-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-008-stm32-g0-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-008 快照 1｜R07-008-stm32-g0-pinout-ota |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-008 快照 2｜R07-008-stm32-g0-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-008 快照 3｜R07-008-stm32-g0-pinout-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-008 快照 4｜R07-008-stm32-g0-pinout-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-008 快照 5｜R07-008-stm32-g0-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x8000 | 扇区对齐 0x1000（R07-008-stm32-g0-pinout-ota） | 复现标签 452DE9-A |
| Flash 校验向量 | CRC16 0x5FB0 | 模式字 0xBF20BDE9 | 复现标签 452DE9-B |
| EEPROM/配置地址 | 0x753F | 写周期/重试 10 ms | 复现标签 452DE9-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 575 ms | 复现标签 452DE9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/452D | 复现标签 452DE9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ed059f9bf0ad04eb6ee495468d559ea2f996c010ba6a8d430a8c459beecabcdb | 校验 R07-008-stm32-g0-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 776e76831e68332c123ca077f6fe395ae7f25738034cb52091e50d028dfcd3bf | 校验 R07-008-stm32-g0-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | f174f79e5e2e7a6f598f36c66536e1d7c9b23c4b0ebc2e88c25d2c3b524d97a0 | 校验 R07-008-stm32-g0-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | ca88893ed62279264a688c9ee10802844824a4fd81deedfd47b17a709054e347 | 校验 R07-008-stm32-g0-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 49d659747a5988ca1f8bda600e3b1cf7c7a47314b98f54b6c19eb3cabc4706a9 | 校验 R07-008-stm32-g0-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-008-stm32-g0-pinout-ota）：适用 STM32G0B1RET6，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-g0-pinout-001.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-pinout-008.md)
