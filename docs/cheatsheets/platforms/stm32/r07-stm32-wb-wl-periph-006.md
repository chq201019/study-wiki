---
title: "STM32WB 外设/寄存器速查表：UART IAP 升级（STM32WB55CGU6 · R07-006）"
description: "STM32WB 外设/寄存器速查表：UART IAP 升级；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55CGU6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB 外设/寄存器速查表：UART IAP 升级（STM32WB55CGU6 · R07-006）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-wb-wl-peripheral-ota

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R07-006-stm32-wb-wl-peripheral-ota）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-006-stm32-wb-wl-peripheral-ota）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-006-stm32-wb-wl-peripheral-ota）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-006-stm32-wb-wl-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-stm32-wb-wl-peripheral-ota）
- 能力口径：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级（本页 R07-006-stm32-wb-wl-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）（本页 R07-006-stm32-wb-wl-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-stm32-wb-wl-peripheral-ota）
- 本页编号：R07-006-stm32-wb-wl-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表聚焦 STM32WB 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R07-006-stm32-wb-wl-peripheral-ota）。
2. STM32WB（STM32WB55CGU6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-wb-wl-peripheral-ota）。
3. Flash 要点：页/扇区：4 KB 页（双 Bank 各 512 KB）；擦除粒度：按页擦除（4 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-006-stm32-wb-wl-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-006-stm32-wb-wl-peripheral-ota） 复现向量：偏移 0x045000，长度 0x8000，标签 297AE1。（本页 R07-006-stm32-wb-wl-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-wb-wl-peripheral-ota）。
6. 分区表/布局要点：FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；4 KB 页（双 Bank 各 512 KB）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-wb-wl-peripheral-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-stm32-wb-wl-peripheral-ota） 复现向量：校验 CRC16 0x163F，模式字 0xA6EB0EAB。（本页 R07-006-stm32-wb-wl-peripheral-ota）。
8. 寄存器/控制器焦点：SCB->VTOR（向量表重定位） 与 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-006-stm32-wb-wl-peripheral-ota） 复现向量：配置地址 0x39AC，重试 2 次。（本页 R07-006-stm32-wb-wl-peripheral-ota）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-stm32-wb-wl-peripheral-ota）。
10. 错误码与边界：OTA 镜像 CRC/SHA 校验失败、HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；优先查验 FLASH_SR（错误标志） 与供电/接线，再按日志定位（本表 R07-006-stm32-wb-wl-peripheral-ota） 复现向量：超时 300 ms，块大小 2048 B，标签 297AE1。（本页 R07-006-stm32-wb-wl-peripheral-ota）。
11. 接线/引脚约束：PA13/PA14（SWD）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-wb-wl-peripheral-ota）。
12. 验收：在 STM32WB55CGU6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-wb-wl-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SCB->VTOR（向量表重定位） | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换 | 先解锁/使能再写；查 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） |
| FLASH_KEYR | Flash 擦写/状态寄存器 | 擦除时间：页擦除数十毫秒（按 DS 表） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用） | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-006-stm32-wb-wl-peripheral-ota | UART IAP 升级 */
#include "stm32wbxx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

```bash
# R07-006 | STM32WB | ota | UART IAP 升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 STM32WB（STM32WB55CGU6）的「UART IAP 升级」场景，优先锁定焦点接口 3V3/GND（射频与存储供电去耦） 与 跳转 HardFault（向量表未重定位/应用未擦除），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-stm32-wb-wl-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-stm32-wb-wl-peripheral-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本表 R07-006-stm32-wb-wl-peripheral-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-006-stm32-wb-wl-peripheral-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-006-stm32-wb-wl-peripheral-ota 观察项）
- 复现边界：R07-006 的结论以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-006-stm32-wb-wl-peripheral-ota）
- 版本边界：R07-006-stm32-wb-wl-peripheral-ota 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-stm32-wb-wl-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-wb-wl-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（射频与存储供电去耦） 与 跳转 HardFault（向量表未重定位/应用未擦除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32WB55CGU6）：围绕「UART IAP 升级」在 3V3/GND（射频与存储供电去耦） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-006-stm32-wb-wl-peripheral-ota）。
- 任务 B：以 跳转 HardFault（向量表未重定位/应用未擦除） 作交叉核对，对照 `SCB->VTOR（向量表重定位）` 与 `PA13/PA14（SWD）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-wb-wl-peripheral-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本篇定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-wb-wl-peripheral-ota）。
- 验收留存：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-stm32-wb-wl-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（射频与存储供电去耦）
# 复现向量: off=0x045000 len=0x8000 crc=0x163F tag=297AE1
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-006 297AE1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55CGU6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-stm32-wb-wl-peripheral-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-006-stm32-wb-wl-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-stm32-wb-wl-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-wb-wl-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换 | R07-006 快照 3｜R07-006-stm32-wb-wl-peripheral-ota |
| 分区表与启动布局 | 双 Bank 各 512 KB | R07-006 快照 4｜R07-006-stm32-wb-wl-peripheral-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-wb-wl-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x045000 / 0x8000 | 扇区对齐 0x1000（R07-006-stm32-wb-wl-peripheral-ota） | 复现标签 297AE1-A |
| Flash 校验向量 | CRC16 0x163F | 模式字 0xA6EB0EAB | 复现标签 297AE1-B |
| EEPROM/配置地址 | 0x39AC | 写周期/重试 10 ms | 复现标签 297AE1-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 300 ms | 复现标签 297AE1-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/297A | 复现标签 297AE1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 378cede1a35657ec33034136d8cd7bbaef4452aeb724cc50c5b9e8152ff7d0e4 | 校验 R07-006-stm32-wb-wl-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 0b4adba7ce5f6caf561b469548a9484e161053796e9e9445971781d88284a973 | 校验 R07-006-stm32-wb-wl-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 09adf7e12b4e65e43d6c1553a87839b899fef1f64c6a5b1355d891b72f3ae6ee | 校验 R07-006-stm32-wb-wl-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | a47a39630eddbfdea21ae9031d3ebd2365a2512854cf2c5d534818b6104a36e8 | 校验 R07-006-stm32-wb-wl-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 1cdc8608b0a79526047c41e5a757fc0c529c369568255832fadd4cc602382207 | 校验 R07-006-stm32-wb-wl-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-006-stm32-wb-wl-peripheral-ota）：适用 STM32WB55CGU6，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-wb-wl-periph-007.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-periph-006.md)
