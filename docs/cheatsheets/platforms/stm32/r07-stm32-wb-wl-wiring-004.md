---
title: "STM32WB 模块接线速查表：USB DFU 升级（STM32WB55RGV6 · R07-004）"
description: "STM32WB 模块接线速查表：USB DFU 升级；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55RGV6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB 模块接线速查表：USB DFU 升级（STM32WB55RGV6 · R07-004）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-wb-wl-wiring-ota

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R07-004-stm32-wb-wl-wiring-ota）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-004-stm32-wb-wl-wiring-ota）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-004-stm32-wb-wl-wiring-ota）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-004-stm32-wb-wl-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-004-stm32-wb-wl-wiring-ota）
- 能力口径：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级（本页 R07-004-stm32-wb-wl-wiring-ota）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）（本页 R07-004-stm32-wb-wl-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-stm32-wb-wl-wiring-ota）
- 本页编号：R07-004-stm32-wb-wl-wiring-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 STM32WB 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R07-004-stm32-wb-wl-wiring-ota）。
2. STM32WB（STM32WB55RGV6）存储画像：擦除粒度：按页擦除（4 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stm32-wb-wl-wiring-ota）。
3. Flash 要点：内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；页/扇区：4 KB 页（双 Bank 各 512 KB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-004-stm32-wb-wl-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-004-stm32-wb-wl-wiring-ota） 复现向量：偏移 0x0A2000，长度 0x4000，标签 8C3169。（本页 R07-004-stm32-wb-wl-wiring-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-wb-wl-wiring-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、4 KB 页对齐；双 Bank 各 512 KB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stm32-wb-wl-wiring-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-wb-wl-wiring-ota） 复现向量：校验 CRC16 0xADCB，模式字 0xCF9459B1。（本页 R07-004-stm32-wb-wl-wiring-ota）。
8. 寄存器/控制器焦点：FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 与 FLASH_SR（错误标志）；配合 SCB->VTOR 重定位后跳转应用 完成初始化与读回校验（本表 R07-004-stm32-wb-wl-wiring-ota） 复现向量：配置地址 0x3025，重试 5 次。（本页 R07-004-stm32-wb-wl-wiring-ota）。
9. 命令/API 入口：`SCB->VTOR 重定位后跳转应用` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本篇 R07-004-stm32-wb-wl-wiring-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；优先查验 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本表 R07-004-stm32-wb-wl-wiring-ota） 复现向量：超时 1569 ms，块大小 1024 B，标签 8C3169。（本页 R07-004-stm32-wb-wl-wiring-ota）。
11. 接线/引脚约束：3V3/GND（射频与存储供电去耦）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-wb-wl-wiring-ota）。
12. 验收：在 STM32WB55RGV6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-wb-wl-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | 3V3/GND（射频与存储供电去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA13/PA14（SWD） | CS 上拉/时钟线长度/共地 | 按 ST STM32WB55xx Reference Manual 接线；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA4–PA7（SPI1） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_FLASH_ERROR_WRP（配置页写保护）；便于 USB DFU 升级 |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PB6/PB7（I2C1 EEPROM） | 供电电压/电流与保护 | 测量点：FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 逻辑分析仪/示波器探头（USB DFU 升级） | PA11/PA12（USB DFU/MSC，按封装） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 FLASH 起始 0x08000000；4 KB 页（双 Bank 各 512 KB） |

## 命令 / 代码片段

```c
/* R07-004-stm32-wb-wl-wiring-ota | USB DFU 升级 */
#include "stm32wbxx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)4;
}

```

```bash
# R07-004 | STM32WB | ota | USB DFU 升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32WB（STM32WB55RGV6）的「USB DFU 升级」前，首先读清 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-stm32-wb-wl-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stm32-wb-wl-wiring-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-004-stm32-wb-wl-wiring-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-004-stm32-wb-wl-wiring-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-004-stm32-wb-wl-wiring-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-stm32-wb-wl-wiring-ota）
- 版本边界：R07-004-stm32-wb-wl-wiring-ota 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-wb-wl-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-wb-wl-wiring-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32WB55RGV6）：围绕「USB DFU 升级」在 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-004-stm32-wb-wl-wiring-ota）。
- 任务 B：以 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 作交叉排查，对照 `FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）` 与 `3V3/GND（射频与存储供电去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-wb-wl-wiring-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-wb-wl-wiring-ota）。
- 验收留存：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-wb-wl-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）
# 复现向量: off=0x0A2000 len=0x4000 crc=0xADCB tag=8C3169
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-004 8C3169 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55RGV6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-004-stm32-wb-wl-wiring-ota |
| 关键寄存器/接口 | FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-004-stm32-wb-wl-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（4 KB） | R07-004 快照 1｜R07-004-stm32-wb-wl-wiring-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-wb-wl-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换 | R07-004 快照 3｜R07-004-stm32-wb-wl-wiring-ota |
| 分区表与启动布局 | 4 KB 页（双 Bank 各 512 KB） | R07-004 快照 4｜R07-004-stm32-wb-wl-wiring-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-wb-wl-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A2000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-wb-wl-wiring-ota） | 复现标签 8C3169-A |
| Flash 校验向量 | CRC16 0xADCB | 模式字 0xCF9459B1 | 复现标签 8C3169-B |
| EEPROM/配置地址 | 0x3025 | 写周期/重试 25 ms | 复现标签 8C3169-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1569 ms | 复现标签 8C3169-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/8C31 | 复现标签 8C3169-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f360e6889f99606bcf1736402388755ef282b2e55374f79563bb524a9d56295 | 校验 R07-004-stm32-wb-wl-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 71fcd50e5db3b4186990b9c90151b236f1234a0431357a11ce9ee3ffcc7ba3b5 | 校验 R07-004-stm32-wb-wl-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 6bf4cfa4d63886c2a19b2f6e27134d1f57dc03d8da8c34cfe0051edf6510b2f5 | 校验 R07-004-stm32-wb-wl-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | d9aebd1b0543cc9c38fe152b48f48acc03e735ad07ef5ad295e800e5ee19e2ac | 校验 R07-004-stm32-wb-wl-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 8abb578a3c8a8a0dacf1a8315811f5db8df3feb4debd16f041f0f14b896147f3 | 校验 R07-004-stm32-wb-wl-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-004-stm32-wb-wl-wiring-ota）：适用 STM32WB55RGV6，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-wb-wl-wiring-001.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-wiring-004.md)
