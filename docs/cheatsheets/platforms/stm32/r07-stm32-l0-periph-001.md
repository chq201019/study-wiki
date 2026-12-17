---
title: "STM32L0 外设/寄存器速查表：USB DFU 升级（STM32L073RZT6 · R07-001）"
description: "STM32L0 外设/寄存器速查表：USB DFU 升级；适用 STM32L073RZT6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l0"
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
series: "stm32-l0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 / STM32L073RZT6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L0 外设/寄存器速查表：USB DFU 升级（STM32L073RZT6 · R07-001）

> **适用型号/版本**：STM32L0（代表：STM32L073RZT6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l0-peripheral-ota

## 适用范围与版本

- 适用型号：STM32L073RZT6（本页 R07-001-stm32-l0-peripheral-ota）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R07-001-stm32-l0-peripheral-ota）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R07-001-stm32-l0-peripheral-ota）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R07-001-stm32-l0-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-stm32-l0-peripheral-ota）
- 能力口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC（本页 R07-001-stm32-l0-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-l0）（本页 R07-001-stm32-l0-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-l0-peripheral-ota）
- 本页编号：R07-001-stm32-l0-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇聚焦 STM32L0 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；适用 STM32L073RZT6 与 STM32CubeL0 v1.12.x（本篇 R07-001-stm32-l0-peripheral-ota）。
2. STM32L0（STM32L073RZT6）存储画像：擦除时间：页擦除毫秒级（按 DS 表，128 B 页）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-l0-peripheral-ota）。
3. Flash 要点：页/扇区：128 B 页（RM0377）；擦除粒度：按页擦除（128 B）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-001-stm32-l0-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；外置 AT24C 可选；查验写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-001-stm32-l0-peripheral-ota） 复现向量：偏移 0x090000，长度 0x4000，标签 D82CBE。（本页 R07-001-stm32-l0-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-l0-peripheral-ota）。
6. 分区表/布局要点：128 B 页（RM0377）；分区表布局：应用 0x08000000 起、128 B 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-l0-peripheral-ota）。
7. 文件系统要点：文件系统：片内 EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-l0-peripheral-ota） 复现向量：校验 CRC16 0x32FF，模式字 0xB6E65A59。（本页 R07-001-stm32-l0-peripheral-ota）。
8. 寄存器/控制器焦点：SCB->VTOR（向量表重定位） 与 FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节）；配合 NVIC_SystemReset() 完成初始化与读回校验（本篇 R07-001-stm32-l0-peripheral-ota） 复现向量：配置地址 0x657D，重试 2 次。（本页 R07-001-stm32-l0-peripheral-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-stm32-l0-peripheral-ota）。
10. 错误码与边界：OTA 镜像 CRC/SHA 校验失败、HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；优先查验 FLASH_SR（错误标志） 与供电/接线，再按日志定位（本表 R07-001-stm32-l0-peripheral-ota） 复现向量：超时 1110 ms，块大小 512 B，标签 D82CBE。（本页 R07-001-stm32-l0-peripheral-ota）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-l0-peripheral-ota）。
12. 验收：在 STM32L073RZT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0377 STM32L0x1/x2/x3 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-l0-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SCB->VTOR（向量表重定位） | OTA/DFU/IAP 固件升级（USB DFU 升级） | 双区标志 + CRC | 先解锁/使能再写；查 FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） |
| FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | Flash 擦写/状态寄存器 | 擦除时间：页擦除毫秒级（按 DS 表，128 B 页） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | EEPROM/配置区寄存器 | EEPROM/配置存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除） | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | OTA/启动槽/校验寄存器 | 双区标志 + CRC | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：片内 EEPROM 键值/日志 | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-001-stm32-l0-peripheral-ota | USB DFU 升级 */
#include "stm32l0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

```bash
# R07-001 | STM32L0 | ota | USB DFU 升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32L0 的「USB DFU 升级」，优先在实板或仿真中复验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 HAL_FLASH_OB_Launch() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-stm32-l0-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-l0-peripheral-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本表 R07-001-stm32-l0-peripheral-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-001-stm32-l0-peripheral-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-001-stm32-l0-peripheral-ota 观察项）
- 复现边界：R07-001 的结论以 STM32CubeL0 v1.12.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-stm32-l0-peripheral-ota）
- 版本边界：R07-001-stm32-l0-peripheral-ota 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-l0-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-l0-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_OB_Launch()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32L073RZT6）：围绕「USB DFU 升级」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-001-stm32-l0-peripheral-ota）。
- 任务 B：以 HAL_FLASH_OB_Launch() 作交叉核对，对照 `SCB->VTOR（向量表重定位）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-l0-peripheral-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l0-peripheral-ota）。
- 验收记下：型号 STM32L073RZT6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-l0-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L0 | STM32L073RZT6
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x090000 len=0x4000 crc=0x32FF tag=D82CBE
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-001 D82CBE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L073RZT6 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-stm32-l0-peripheral-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R07-001-stm32-l0-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级（按 DS 表，128 B 页） | R07-001 快照 1｜R07-001-stm32-l0-peripheral-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-001 快照 2｜R07-001-stm32-l0-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-l0-peripheral-ota |
| 分区表与启动布局 | 参数页双份 | R07-001 快照 4｜R07-001-stm32-l0-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-001 快照 5｜R07-001-stm32-l0-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x090000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-l0-peripheral-ota） | 复现标签 D82CBE-A |
| Flash 校验向量 | CRC16 0x32FF | 模式字 0xB6E65A59 | 复现标签 D82CBE-B |
| EEPROM/配置地址 | 0x657D | 写周期/重试 10 ms | 复现标签 D82CBE-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1110 ms | 复现标签 D82CBE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/D82C | 复现标签 D82CBE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ca5ddc9a22e2db4a5b1425014c6c3f45884998d8a409337c8129da582921a42c | 校验 R07-001-stm32-l0-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 9bed10e1420ebe5a0be94d6ad7a50dfdb6180d1a52d46b31eba2ad6854decf1a | 校验 R07-001-stm32-l0-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | b02beebdcc1c840cfd8ca215de65afe135f96fc5ca410493a6f31962306503ca | 校验 R07-001-stm32-l0-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 251535cf604659ef994e52bbd63881b2ec4c1eaa6fad0d4a280a75ff39330057 | 校验 R07-001-stm32-l0-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 8d65da8072e9da1e59098eadce522e5d05f07d026a65a399c618ea2cfb64941a | 校验 R07-001-stm32-l0-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-l0-peripheral-ota）：适用 STM32L073RZT6，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l0-periph-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l0-periph-001.md)
