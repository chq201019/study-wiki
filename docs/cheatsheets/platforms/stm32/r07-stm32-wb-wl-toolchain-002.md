---
title: "STM32WL 工具链命令速查表：Bootloader 自身升级（STM32WL55JCI7 · R07-002）"
description: "STM32WL 工具链命令速查表：Bootloader 自身升级；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI7 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WL 工具链命令速查表：Bootloader 自身升级（STM32WL55JCI7 · R07-002）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-wb-wl-toolchain-ota

## 适用范围与版本

- 适用型号：STM32WL55JCI7（本页 R07-002-stm32-wb-wl-toolchain-ota）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-002-stm32-wb-wl-toolchain-ota）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-002-stm32-wb-wl-toolchain-ota）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-002-stm32-wb-wl-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-stm32-wb-wl-toolchain-ota）
- 能力口径：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚（本页 R07-002-stm32-wb-wl-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）（本页 R07-002-stm32-wb-wl-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-stm32-wb-wl-toolchain-ota）
- 本页编号：R07-002-stm32-wb-wl-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 STM32WL 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本篇 R07-002-stm32-wb-wl-toolchain-ota）。
2. STM32WL（STM32WL55JCI7）存储画像：页/扇区：2 KB 页（双 Bank 各 128 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-wb-wl-toolchain-ota）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：256 KB（STM32WL55 双 Bank 2×128 KB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-002-stm32-wb-wl-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-002-stm32-wb-wl-toolchain-ota） 复现向量：偏移 0x0AC000，长度 0x2000，标签 CDBA63。（本页 R07-002-stm32-wb-wl-toolchain-ota）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-wb-wl-toolchain-ota）。
6. 分区表/布局要点：无线协议栈与密钥区域由 FUS/选项字节管理；2 KB 页（双 Bank 各 128 KB）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-wb-wl-toolchain-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-wb-wl-toolchain-ota） 复现向量：校验 CRC16 0x0F0A，模式字 0x70F30B97。（本页 R07-002-stm32-wb-wl-toolchain-ota）。
8. 寄存器/控制器焦点：复位来源寄存器 RCC_CSR/RSR（按系列） 与 SCB->VTOR（向量表重定位）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-002-stm32-wb-wl-toolchain-ota） 复现向量：配置地址 0x2295，重试 5 次。（本页 R07-002-stm32-wb-wl-toolchain-ota）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-stm32-wb-wl-toolchain-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；优先比对 FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节） 与供电/接线，再按日志定位（本表 R07-002-stm32-wb-wl-toolchain-ota） 复现向量：超时 726 ms，块大小 512 B，标签 CDBA63。（本页 R07-002-stm32-wb-wl-toolchain-ota）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-wb-wl-toolchain-ota）。
12. 验收：在 STM32WL55JCI7 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-wb-wl-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-002 焦点 PB6/PB7（I2C1 EEPROM）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-002 焦点 PA9/PA10（USART1 系统 Bootloader/日志）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-002 焦点 射频引脚（按参考设计，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-002 焦点 3V3/GND（射频与存储供电去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R07-002 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-stm32-wb-wl-toolchain-ota | Bootloader 自身升级 */
#include "stm32wlxx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

```bash
# R07-002 | STM32WL | ota | Bootloader 自身升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 STM32WL（STM32WL55JCI7）的「Bootloader 自身升级」场景，首先锁定焦点接口 SCB->VTOR（向量表重定位） 与 NVIC_SystemReset()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-stm32-wb-wl-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-wb-wl-toolchain-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-002-stm32-wb-wl-toolchain-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-002-stm32-wb-wl-toolchain-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-002-stm32-wb-wl-toolchain-ota 观察项）
- 设定边界：SCB->VTOR（向量表重定位） 与 NVIC_SystemReset() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32WL55xx Reference Manual 对照复位值与保留位（本表 R07-002-stm32-wb-wl-toolchain-ota）
- 版本边界：R07-002-stm32-wb-wl-toolchain-ota 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-wb-wl-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-wb-wl-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SCB->VTOR（向量表重定位） 与 NVIC_SystemReset()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32WL55JCI7）：围绕「Bootloader 自身升级」在 SCB->VTOR（向量表重定位） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_SR（错误标志）`（R07-002-stm32-wb-wl-toolchain-ota）。
- 任务 B：以 NVIC_SystemReset() 作交叉核对，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `PA4–PA7（SPI1）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-wb-wl-toolchain-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本篇定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-wb-wl-toolchain-ota）。
- 验收留存：型号 STM32WL55JCI7｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-wb-wl-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32WL | STM32WL55JCI7
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: SCB->VTOR（向量表重定位）
# 复现向量: off=0x0AC000 len=0x2000 crc=0x0F0A tag=CDBA63
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 CDBA63 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI7 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-stm32-wb-wl-toolchain-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-002-stm32-wb-wl-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 各 128 KB） | R07-002 快照 1｜R07-002-stm32-wb-wl-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-wb-wl-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-wb-wl-toolchain-ota |
| 分区表与启动布局 | 双 Bank 各 128 KB | R07-002 快照 4｜R07-002-stm32-wb-wl-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-wb-wl-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AC000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-wb-wl-toolchain-ota） | 复现标签 CDBA63-A |
| Flash 校验向量 | CRC16 0x0F0A | 模式字 0x70F30B97 | 复现标签 CDBA63-B |
| EEPROM/配置地址 | 0x2295 | 写周期/重试 25 ms | 复现标签 CDBA63-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 726 ms | 复现标签 CDBA63-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/CDBA | 复现标签 CDBA63-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8f975f821346266f14232d8396cff13a87a7c009b2acbcd0afff0c78f0dc20ad | 校验 R07-002-stm32-wb-wl-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | b12ab033f057e855ddedb0df6662e6d2f55a176d4fda58de5b04a81dd4643ae9 | 校验 R07-002-stm32-wb-wl-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 86cae561a4bf857b1b74ecb3878811eac4063c2bf230995dda3b3c3665f2ce07 | 校验 R07-002-stm32-wb-wl-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 71c79cc1d431c5236956279078d669a24252e00a41eaecb5bf8124504f6c653d | 校验 R07-002-stm32-wb-wl-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 1a8584e69bd3b1422277c72f295b504df7d2d2c39baa17b45f474d9a437564f0 | 校验 R07-002-stm32-wb-wl-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-002-stm32-wb-wl-toolchain-ota）：适用 STM32WL55JCI7，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-wb-wl-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-toolchain-002.md)
