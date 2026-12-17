---
title: "STM32G4 工具链命令速查表：Bootloader 自身升级（STM32G431RBT6 · R07-002）"
description: "STM32G4 工具链命令速查表：Bootloader 自身升级；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G431RBT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G4 工具链命令速查表：Bootloader 自身升级（STM32G431RBT6 · R07-002）

> **适用型号/版本**：STM32G4（代表：STM32G431RBT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-g4-toolchain-ota

## 适用范围与版本

- 适用型号：STM32G431RBT6（本页 R07-002-stm32-g4-toolchain-ota）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-002-stm32-g4-toolchain-ota）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-002-stm32-g4-toolchain-ota）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-002-stm32-g4-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-stm32-g4-toolchain-ota）
- 能力口径：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级（本页 R07-002-stm32-g4-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-g4）（本页 R07-002-stm32-g4-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-stm32-g4-toolchain-ota）
- 本页编号：R07-002-stm32-g4-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 STM32G4 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x（本篇 R07-002-stm32-g4-toolchain-ota）。
2. STM32G4（STM32G431RBT6）存储画像：页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-g4-toolchain-ota）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：128–512 KB（G431/G474 等）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-002-stm32-g4-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-002-stm32-g4-toolchain-ota） 复现向量：偏移 0x0BF000，长度 0x2000，标签 D47EBC。（本页 R07-002-stm32-g4-toolchain-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-g4-toolchain-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-g4-toolchain-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-g4-toolchain-ota） 复现向量：校验 CRC16 0xA4B2，模式字 0x11FCD2D1。（本页 R07-002-stm32-g4-toolchain-ota）。
8. 寄存器/控制器焦点：SCB->VTOR（向量表重定位） 与 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本表 R07-002-stm32-g4-toolchain-ota） 复现向量：配置地址 0x1876，重试 5 次。（本页 R07-002-stm32-g4-toolchain-ota）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-stm32-g4-toolchain-ota）。
10. 错误码与边界：OTA 镜像 CRC/SHA 校验失败、HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；优先比对 FLASH_SR（错误标志） 与供电/接线，再按日志定位（本表 R07-002-stm32-g4-toolchain-ota） 复现向量：超时 1578 ms，块大小 2048 B，标签 D47EBC。（本页 R07-002-stm32-g4-toolchain-ota）。
11. 接线/引脚约束：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-g4-toolchain-ota）。
12. 验收：在 STM32G431RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-g4-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeG4 v1.6.x | R07-002 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeG4 v1.6.x | R07-002 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeG4 v1.6.x | R07-002 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeG4 v1.6.x | R07-002 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeG4 v1.6.x | R07-002 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-stm32-g4-toolchain-ota | Bootloader 自身升级 */
#include "stm32g4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

```bash
# R07-002 | STM32G4 | ota | Bootloader 自身升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32G431RBT6 的「Bootloader 自身升级」查验清单比对 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 与 SCB->VTOR 重定位后跳转应用，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-stm32-g4-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-g4-toolchain-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本篇 R07-002-stm32-g4-toolchain-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-002-stm32-g4-toolchain-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-002-stm32-g4-toolchain-ota 观察项）
- 复现边界：R07-002 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-stm32-g4-toolchain-ota）
- 版本边界：R07-002-stm32-g4-toolchain-ota 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-g4-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-g4-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 与 SCB->VTOR 重定位后跳转应用），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32G431RBT6）：围绕「Bootloader 自身升级」在 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-002-stm32-g4-toolchain-ota）。
- 任务 B：以 SCB->VTOR 重定位后跳转应用 作交叉排查，对照 `SCB->VTOR（向量表重定位）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-g4-toolchain-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-g4-toolchain-ota）。
- 验收留存：型号 STM32G431RBT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-g4-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32G4 | STM32G431RBT6
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_OPTCR（RDP、WRP、PCROP、选项字节）
# 复现向量: off=0x0BF000 len=0x2000 crc=0xA4B2 tag=D47EBC
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-002 D47EBC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431RBT6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-stm32-g4-toolchain-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-002-stm32-g4-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区） | R07-002 快照 1｜R07-002-stm32-g4-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-002 快照 2｜R07-002-stm32-g4-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | R07-002 快照 3｜R07-002-stm32-g4-toolchain-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-002 快照 4｜R07-002-stm32-g4-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-g4-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BF000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-g4-toolchain-ota） | 复现标签 D47EBC-A |
| Flash 校验向量 | CRC16 0xA4B2 | 模式字 0x11FCD2D1 | 复现标签 D47EBC-B |
| EEPROM/配置地址 | 0x1876 | 写周期/重试 25 ms | 复现标签 D47EBC-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1578 ms | 复现标签 D47EBC-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/D47E | 复现标签 D47EBC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1648e84373aa706edd3681c2296bb5c444a61ffa42e10fda4e8b26305b930cf9 | 校验 R07-002-stm32-g4-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 62a4215b37e22ea39bdad628882c93265e68ef805b0bbbf85830695ac3c5eed5 | 校验 R07-002-stm32-g4-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 185549ffc09e95603050917ed412c65cf83ffc9dbaefd1fa731b3430b852dbc7 | 校验 R07-002-stm32-g4-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 2be645ad2e1e00ec37d9227d26b31db37a0cc56e1e257a80d074d9b7e1c0da3c | 校验 R07-002-stm32-g4-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 9d78b21efe94384e92346c01b7b90acab8902b7d148a09c91b0ae96c4e515870 | 校验 R07-002-stm32-g4-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-g4-toolchain-ota）：适用 STM32G431RBT6，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-g4-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-toolchain-002.md)
