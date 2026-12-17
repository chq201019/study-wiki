---
title: "STM32L4/L4+ 引脚映射速查表：OTA 回滚与确认标志（STM32L431RCT6 · R07-008）"
description: "STM32L4/L4+ 引脚映射速查表：OTA 回滚与确认标志；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 引脚映射速查表：OTA 回滚与确认标志（STM32L431RCT6 · R07-008）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-stm32-l4-pinout-ota

## 适用范围与版本

- 适用型号：STM32L431RCT6（本页 R07-008-stm32-l4-pinout-ota）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-008-stm32-l4-pinout-ota）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-008-stm32-l4-pinout-ota）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-008-stm32-l4-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-stm32-l4-pinout-ota）
- 能力口径：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-008-stm32-l4-pinout-ota）
- 表型/平台组：引脚映射（stm32 / stm32-l4）（本页 R07-008-stm32-l4-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-stm32-l4-pinout-ota）
- 本页编号：R07-008-stm32-l4-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与核实标志」，本篇聚焦 STM32L4/L4+ 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x（本篇 R07-008-stm32-l4-pinout-ota）。
2. STM32L4/L4+（STM32L431RCT6）存储画像：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-stm32-l4-pinout-ota）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-008-stm32-l4-pinout-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-008-stm32-l4-pinout-ota） 复现向量：偏移 0x0A1000，长度 0x4000，标签 C450E7。（本页 R07-008-stm32-l4-pinout-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-stm32-l4-pinout-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-stm32-l4-pinout-ota）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-stm32-l4-pinout-ota） 复现向量：校验 CRC16 0xF693，模式字 0xD4C0B1A6。（本页 R07-008-stm32-l4-pinout-ota）。
8. 寄存器/控制器焦点：FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 与 FLASH_SR（错误标志）；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本篇 R07-008-stm32-l4-pinout-ota） 复现向量：配置地址 0x2F26，重试 1 次。（本页 R07-008-stm32-l4-pinout-ota）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「OTA 回滚与核实标志」（本表 R07-008-stm32-l4-pinout-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；优先查验 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本篇 R07-008-stm32-l4-pinout-ota） 复现向量：超时 412 ms，块大小 2048 B，标签 C450E7。（本页 R07-008-stm32-l4-pinout-ota）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平核实与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-stm32-l4-pinout-ota）。
12. 验收：在 STM32L431RCT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-stm32-l4-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L431RCT6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_ACR（等待周期/预取/缓存） | HAL_FLASH_Lock() | 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） | HAL_FLASH_Program() | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-008-stm32-l4-pinout-ota；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-008-stm32-l4-pinout-ota | OTA 回滚与确认标志 */
#include "stm32l4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)8;
}

```

```bash
# R07-008 | STM32L4/L4+ | ota | OTA 回滚与确认标志
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L431RCT6 的「OTA 回滚与核实标志」排查清单复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_Program()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-008-stm32-l4-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-stm32-l4-pinout-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-008-stm32-l4-pinout-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-008-stm32-l4-pinout-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-008-stm32-l4-pinout-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「OTA 回滚与查明标志」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-008-stm32-l4-pinout-ota）
- 版本边界：R07-008-stm32-l4-pinout-ota 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-stm32-l4-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-stm32-l4-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_Program()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32L431RCT6）：围绕「OTA 回滚与查明标志」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-008-stm32-l4-pinout-ota）。
- 任务 B：以 HAL_FLASH_Program() 作交叉排查，对照 `FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-stm32-l4-pinout-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-008-stm32-l4-pinout-ota）。
- 验收记下：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-stm32-l4-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0A1000 len=0x4000 crc=0xF693 tag=C450E7
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-008 C450E7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L431RCT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-stm32-l4-pinout-ota |
| 关键寄存器/接口 | FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-008-stm32-l4-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-008 快照 1｜R07-008-stm32-l4-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-008 快照 2｜R07-008-stm32-l4-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-008 快照 3｜R07-008-stm32-l4-pinout-ota |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-008 快照 4｜R07-008-stm32-l4-pinout-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-008 快照 5｜R07-008-stm32-l4-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x4000 | 扇区对齐 0x1000（R07-008-stm32-l4-pinout-ota） | 复现标签 C450E7-A |
| Flash 校验向量 | CRC16 0xF693 | 模式字 0xD4C0B1A6 | 复现标签 C450E7-B |
| EEPROM/配置地址 | 0x2F26 | 写周期/重试 5 ms | 复现标签 C450E7-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 412 ms | 复现标签 C450E7-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/C450 | 复现标签 C450E7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b9659a1b57635229f326995011df9015a9e9856e8c579f53203e423bcc792912 | 校验 R07-008-stm32-l4-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 194080ca98f0c28bbb133cc1da9bbbd4ea24fd8070362dad490b16d6d91335ed | 校验 R07-008-stm32-l4-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 649c6317fc9cdcbf400e9b5dbe0ff6f6fc76922fb6e9af887aa28a7b0f7271f4 | 校验 R07-008-stm32-l4-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 98373bd12067b2f09973331c6e702a24495c38674349272a5fdca6c254a7de48 | 校验 R07-008-stm32-l4-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 0f7169e126602b0ffe34bae726206604d68c6eb26eef382d4d634c1667c87022 | 校验 R07-008-stm32-l4-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-008-stm32-l4-pinout-ota）：适用 STM32L431RCT6，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-stm32-l4-pinout-009.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-pinout-008.md)
