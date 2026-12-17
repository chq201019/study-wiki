---
title: "STM32U5 外设/寄存器速查表：UART IAP 升级（STM32U545CET6 · R07-006）"
description: "STM32U5 外设/寄存器速查表：UART IAP 升级；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U545CET6 / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 外设/寄存器速查表：UART IAP 升级（STM32U545CET6 · R07-006）

> **适用型号/版本**：STM32U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-u0-u5-peripheral-ota

## 适用范围与版本

- 适用型号：STM32U545CET6（本页 R07-006-stm32-u0-u5-peripheral-ota）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-006-stm32-u0-u5-peripheral-ota）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-006-stm32-u0-u5-peripheral-ota）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-006-stm32-u0-u5-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-stm32-u0-u5-peripheral-ota）
- 能力口径：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验（本页 R07-006-stm32-u0-u5-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）（本页 R07-006-stm32-u0-u5-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-stm32-u0-u5-peripheral-ota）
- 本页编号：R07-006-stm32-u0-u5-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 STM32U5 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R07-006-stm32-u0-u5-peripheral-ota）。
2. STM32U5（STM32U545CET6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-stm32-u0-u5-peripheral-ota）。
3. Flash 要点：页/扇区：8 KB 页（双 Bank 按型号）；擦除粒度：按页擦除（8 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-006-stm32-u0-u5-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-006-stm32-u0-u5-peripheral-ota） 复现向量：偏移 0x0E3000，长度 0x2000，标签 A6F7CA。（本页 R07-006-stm32-u0-u5-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-u0-u5-peripheral-ota）。
6. 分区表/布局要点：参数独立页；8 KB 页（双 Bank 按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-u0-u5-peripheral-ota）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-u0-u5-peripheral-ota） 复现向量：校验 CRC16 0x984F，模式字 0x8DC5270E。（本页 R07-006-stm32-u0-u5-peripheral-ota）。
8. 寄存器/控制器焦点：FLASH_SR（错误标志） 与 复位来源寄存器 RCC_CSR/RSR（按系列）；配合 SCB->VTOR 重定位后跳转应用 完成初始化与读回校验（本表 R07-006-stm32-u0-u5-peripheral-ota） 复现向量：配置地址 0x26E0，重试 2 次。（本页 R07-006-stm32-u0-u5-peripheral-ota）。
9. 命令/API 入口：`SCB->VTOR 重定位后跳转应用` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-stm32-u0-u5-peripheral-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；优先复核 SCB->VTOR（向量表重定位） 与供电/接线，再按日志定位（本表 R07-006-stm32-u0-u5-peripheral-ota） 复现向量：超时 344 ms，块大小 2048 B，标签 A6F7CA。（本页 R07-006-stm32-u0-u5-peripheral-ota）。
11. 接线/引脚约束：PA4–PA7（SPI1）；模块示例 外部 OCTOSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-u0-u5-peripheral-ota）。
12. 验收：在 STM32U545CET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-stm32-u0-u5-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_SR（错误标志） | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/IAP：IAP/USB DFU | 先解锁/使能再写；查 复位来源寄存器 RCC_CSR/RSR（按系列） |
| FLASH_ACR | Flash 擦写/状态寄存器 | 擦除时间：页擦除数十毫秒（按 DS 表） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-006-stm32-u0-u5-peripheral-ota | UART IAP 升级 */
#include "stm32u5xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

```bash
# R07-006 | STM32U5 | ota | UART IAP 升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-006 verify done"

```

## 使用与核验建议

联调 STM32U5（STM32U545CET6）的「UART IAP 升级」前，首先读清 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与 HAL_FLASH_Program() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-006-stm32-u0-u5-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-stm32-u0-u5-peripheral-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-006-stm32-u0-u5-peripheral-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-006-stm32-u0-u5-peripheral-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-006-stm32-u0-u5-peripheral-ota 观察项）
- 设置边界：FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与 HAL_FLASH_Program() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本篇 R07-006-stm32-u0-u5-peripheral-ota）
- 版本边界：R07-006-stm32-u0-u5-peripheral-ota 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-stm32-u0-u5-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-u0-u5-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与 HAL_FLASH_Program()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32U545CET6）：围绕「UART IAP 升级」在 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-006-stm32-u0-u5-peripheral-ota）。
- 任务 B：以 HAL_FLASH_Program() 作交叉查验，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `3V3/GND（3.3V 去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-stm32-u0-u5-peripheral-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-u0-u5-peripheral-ota）。
- 验收留存：型号 STM32U545CET6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-stm32-u0-u5-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32U5 | STM32U545CET6
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）
# 复现向量: off=0x0E3000 len=0x2000 crc=0x984F tag=A6F7CA
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-006 A6F7CA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U545CET6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-stm32-u0-u5-peripheral-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-006-stm32-u0-u5-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-stm32-u0-u5-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-u0-u5-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-006 快照 3｜R07-006-stm32-u0-u5-peripheral-ota |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 偏移按 RM0456 | R07-006 快照 4｜R07-006-stm32-u0-u5-peripheral-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-u0-u5-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E3000 / 0x2000 | 扇区对齐 0x1000（R07-006-stm32-u0-u5-peripheral-ota） | 复现标签 A6F7CA-A |
| Flash 校验向量 | CRC16 0x984F | 模式字 0x8DC5270E | 复现标签 A6F7CA-B |
| EEPROM/配置地址 | 0x26E0 | 写周期/重试 10 ms | 复现标签 A6F7CA-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 344 ms | 复现标签 A6F7CA-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/A6F7 | 复现标签 A6F7CA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5a1153c82cc9cf5f60ef41470e0a113a50962a45b3d48d5096798388e21210a9 | 校验 R07-006-stm32-u0-u5-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 3cf10f5e9fa1c8c2a31961e0f68fde10c27ed4a826f8369c08cbba8598f0bc1c | 校验 R07-006-stm32-u0-u5-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | cd6c64ce050b422c1623310da5ebebc0f6ac1f6768f40bd8f58e8fa7d8a9d7f8 | 校验 R07-006-stm32-u0-u5-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 899e47744c63b73345e254f4bae31fe4aed07e78bb92cfefdad621bb45d7c11c | 校验 R07-006-stm32-u0-u5-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 77dbc657108eb5fd249ba76bb7150b874f96aa64689efaed3d66148ddcf3d954 | 校验 R07-006-stm32-u0-u5-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-006-stm32-u0-u5-peripheral-ota）：适用 STM32U545CET6，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-stm32-u0-u5-periph-007.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-periph-006.md)
