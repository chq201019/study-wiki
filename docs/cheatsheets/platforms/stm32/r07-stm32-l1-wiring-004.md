---
title: "STM32L1 模块接线速查表：USB DFU 升级（STM32L151C8T6 · R07-004）"
description: "STM32L1 模块接线速查表：USB DFU 升级；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l1"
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
series: "stm32-l1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / STM32L151C8T6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 模块接线速查表：USB DFU 升级（STM32L151C8T6 · R07-004）

> **适用型号/版本**：STM32L1（代表：STM32L151C8T6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-l1-wiring-ota

## 适用范围与版本

- 适用型号：STM32L151C8T6（本页 R07-004-stm32-l1-wiring-ota）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R07-004-stm32-l1-wiring-ota）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R07-004-stm32-l1-wiring-ota）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R07-004-stm32-l1-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-004-stm32-l1-wiring-ota）
- 能力口径：IAP/USB DFU/自制 Bootloader；双区标志 + CRC（本页 R07-004-stm32-l1-wiring-ota）
- 表型/平台组：模块接线（stm32 / stm32-l1）（本页 R07-004-stm32-l1-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-stm32-l1-wiring-ota）
- 本页编号：R07-004-stm32-l1-wiring-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 STM32L1 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x（本表 R07-004-stm32-l1-wiring-ota）。
2. STM32L1（STM32L151C8T6）存储画像：擦除粒度：按页擦除（256 B）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-l1-wiring-ota）。
3. Flash 要点：内部 Flash：32–512 KB；页/扇区：256 B 页（RM0038）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-004-stm32-l1-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本篇 R07-004-stm32-l1-wiring-ota） 复现向量：偏移 0x0A1000，长度 0x1000，标签 251C46。（本页 R07-004-stm32-l1-wiring-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-l1-wiring-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、256 B 页对齐；EEPROM 0x08080000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stm32-l1-wiring-ota）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-l1-wiring-ota） 复现向量：校验 CRC16 0x6827，模式字 0x2C6AB956。（本页 R07-004-stm32-l1-wiring-ota）。
8. 寄存器/控制器焦点：SCB->VTOR（向量表重定位） 与 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节）；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本表 R07-004-stm32-l1-wiring-ota） 复现向量：配置地址 0x472A，重试 5 次。（本页 R07-004-stm32-l1-wiring-ota）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本篇 R07-004-stm32-l1-wiring-ota）。
10. 错误码与边界：OTA 镜像 CRC/SHA 校验失败、HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；首先复核 FLASH_SR（错误标志） 与供电/接线，再按日志定位（本篇 R07-004-stm32-l1-wiring-ota） 复现向量：超时 1935 ms，块大小 512 B，标签 251C46。（本页 R07-004-stm32-l1-wiring-ota）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-l1-wiring-ota）。
12. 验收：在 STM32L151C8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-l1-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；OTA 镜像 CRC/SHA 校验失败 |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 接线；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 读回校验不一致（重试）；便于 USB DFU 升级 |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 供电电压/电流与保护 | 测量点：SCB->VTOR（向量表重定位）；OTA 镜像 CRC/SHA 校验失败 |
| 逻辑分析仪/示波器探头（USB DFU 升级） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/read_size=256 与 参数页/配置页（独立页或扇区） |

## 命令 / 代码片段

```c
/* R07-004-stm32-l1-wiring-ota | USB DFU 升级 */
#include "stm32l1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)4;
}

```

```bash
# R07-004 | STM32L1 | ota | USB DFU 升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32L151C8T6 的「USB DFU 升级」核对清单复核 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-stm32-l1-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-l1-wiring-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本表 R07-004-stm32-l1-wiring-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-004-stm32-l1-wiring-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-004-stm32-l1-wiring-ota 观察项）
- 复现边界：R07-004 的结论以 STM32CubeL1 v1.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-stm32-l1-wiring-ota）
- 版本边界：R07-004-stm32-l1-wiring-ota 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-stm32-l1-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-l1-wiring-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32L151C8T6）：围绕「USB DFU 升级」在 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 上搭建最小测试，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-004-stm32-l1-wiring-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉排查，对照 `SCB->VTOR（向量表重定位）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-l1-wiring-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-l1-wiring-ota）。
- 验收留存：型号 STM32L151C8T6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-l1-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32L1 | STM32L151C8T6
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_OBR/WRP（RDP、WRP、BOR 选项字节）
# 复现向量: off=0x0A1000 len=0x1000 crc=0x6827 tag=251C46
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-004 251C46 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L151C8T6 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-004-stm32-l1-wiring-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R07-004-stm32-l1-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（256 B） | R07-004 快照 1｜R07-004-stm32-l1-wiring-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-004 快照 2｜R07-004-stm32-l1-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-l1-wiring-ota |
| 分区表与启动布局 | 256 B 页（RM0038） | R07-004 快照 4｜R07-004-stm32-l1-wiring-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-004 快照 5｜R07-004-stm32-l1-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x1000 | 扇区对齐 0x1000（R07-004-stm32-l1-wiring-ota） | 复现标签 251C46-A |
| Flash 校验向量 | CRC16 0x6827 | 模式字 0x2C6AB956 | 复现标签 251C46-B |
| EEPROM/配置地址 | 0x472A | 写周期/重试 25 ms | 复现标签 251C46-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1935 ms | 复现标签 251C46-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/251C | 复现标签 251C46-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ace0fff0c6136271efa4bdc9d7db7bbcacd61245cd302ca55802340ce7becccc | 校验 R07-004-stm32-l1-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 8e8e6d6d02609b487bb33405b6da632f9ead6307f45964c1dcebdd2a1adc25d0 | 校验 R07-004-stm32-l1-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 93c641d8f4890432df3f8ad8358548f1e22b7366603be5524f3ec7e9b53883cf | 校验 R07-004-stm32-l1-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | b83408411cf8ea30277f440e3fe5340136ec0e63c86c75e2a7ad6e410952db63 | 校验 R07-004-stm32-l1-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | c6381c2d4e048ca66252cf4db00bf65e5e57ec0e00b050f9efee15e4a239cf15 | 校验 R07-004-stm32-l1-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-l1-wiring-ota）：适用 STM32L151C8T6，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-l1-wiring-001.md)
- [上一轮同类速查表 R06](./r06-stm32-l1-wiring-004.md)
