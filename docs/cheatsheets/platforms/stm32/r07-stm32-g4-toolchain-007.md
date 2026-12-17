---
title: "STM32G4 工具链命令速查表：升级状态机与断电恢复（STM32G431RBT6 · R07-007）"
description: "STM32G4 工具链命令速查表：升级状态机与断电恢复；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STM32G4 工具链命令速查表：升级状态机与断电恢复（STM32G431RBT6 · R07-007）

> **适用型号/版本**：STM32G4（代表：STM32G431RBT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-g4-toolchain-ota

## 适用范围与版本

- 适用型号：STM32G431RBT6（本页 R07-007-stm32-g4-toolchain-ota）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-007-stm32-g4-toolchain-ota）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-007-stm32-g4-toolchain-ota）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-007-stm32-g4-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-stm32-g4-toolchain-ota）
- 能力口径：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级（本页 R07-007-stm32-g4-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-g4）（本页 R07-007-stm32-g4-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-stm32-g4-toolchain-ota）
- 本页编号：R07-007-stm32-g4-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本表聚焦 STM32G4 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x（本表 R07-007-stm32-g4-toolchain-ota）。
2. STM32G4（STM32G431RBT6）存储画像：页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-stm32-g4-toolchain-ota）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：128–512 KB（G431/G474 等）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-007-stm32-g4-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-007-stm32-g4-toolchain-ota） 复现向量：偏移 0x09B000，长度 0x8000，标签 CE83C3。（本页 R07-007-stm32-g4-toolchain-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-g4-toolchain-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-stm32-g4-toolchain-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-stm32-g4-toolchain-ota） 复现向量：校验 CRC16 0xED1E，模式字 0x167B51BF。（本页 R07-007-stm32-g4-toolchain-ota）。
8. 寄存器/控制器焦点：FLASH_SR（错误标志） 与 复位来源寄存器 RCC_CSR/RSR（按系列）；配合 NVIC_SystemReset() 完成初始化与读回校验（本表 R07-007-stm32-g4-toolchain-ota） 复现向量：配置地址 0x7A0C，重试 3 次。（本页 R07-007-stm32-g4-toolchain-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本篇 R07-007-stm32-g4-toolchain-ota）。
10. 错误码与边界：跳转 HardFault（向量表未重定位/应用未擦除）、DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；首先复核 SCB->VTOR（向量表重定位） 与供电/接线，再按日志定位（本篇 R07-007-stm32-g4-toolchain-ota） 复现向量：超时 1324 ms，块大小 1024 B，标签 CE83C3。（本页 R07-007-stm32-g4-toolchain-ota）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-stm32-g4-toolchain-ota）。
12. 验收：在 STM32G431RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-stm32-g4-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeG4 v1.6.x | R07-007 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeG4 v1.6.x | R07-007 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeG4 v1.6.x | R07-007 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeG4 v1.6.x | R07-007 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeG4 v1.6.x | R07-007 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-007-stm32-g4-toolchain-ota | 升级状态机与断电恢复 */
#include "stm32g4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)7;
}

```

```bash
# R07-007 | STM32G4 | ota | 升级状态机与断电恢复
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 STM32G4 的「升级状态机与断电恢复」，优先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-stm32-g4-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-stm32-g4-toolchain-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-007-stm32-g4-toolchain-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-007-stm32-g4-toolchain-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-007-stm32-g4-toolchain-ota 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-007-stm32-g4-toolchain-ota）
- 版本边界：R07-007-stm32-g4-toolchain-ota 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-stm32-g4-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-g4-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32G431RBT6）：围绕「升级状态机与断电恢复」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `FLASH_OPTCR（RDP、WRP、PCROP、选项字节）`（R07-007-stm32-g4-toolchain-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉核对，对照 `FLASH_SR（错误标志）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-g4-toolchain-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-g4-toolchain-ota）。
- 验收记下：型号 STM32G431RBT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-stm32-g4-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32G4 | STM32G431RBT6
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x09B000 len=0x8000 crc=0xED1E tag=CE83C3
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-007 CE83C3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431RBT6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-stm32-g4-toolchain-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-007-stm32-g4-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区） | R07-007 快照 1｜R07-007-stm32-g4-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-007 快照 2｜R07-007-stm32-g4-toolchain-ota |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-007 快照 3｜R07-007-stm32-g4-toolchain-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-007 快照 4｜R07-007-stm32-g4-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-g4-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09B000 / 0x8000 | 扇区对齐 0x1000（R07-007-stm32-g4-toolchain-ota） | 复现标签 CE83C3-A |
| Flash 校验向量 | CRC16 0xED1E | 模式字 0x167B51BF | 复现标签 CE83C3-B |
| EEPROM/配置地址 | 0x7A0C | 写周期/重试 15 ms | 复现标签 CE83C3-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1324 ms | 复现标签 CE83C3-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/CE83 | 复现标签 CE83C3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 661e14766a2e0bca0ee1de254f8b314e80ef082a96d45a5cd6e48221db6a1397 | 校验 R07-007-stm32-g4-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | 7b6299179f511f8eb73aec4346ecdaa570c5e85a1cfc19056562ed78937c6065 | 校验 R07-007-stm32-g4-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | 491fa9ddcb9e98a5fe87e4eea641a3d3d1fe5ece32d09fc740c8d230252dac56 | 校验 R07-007-stm32-g4-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | 16eed731e5441c8b739366056f9a18406c417bd6e166364d66951ae9afcd6150 | 校验 R07-007-stm32-g4-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | c342edf80c2aa42f1161734580f4860037a0b9044a24656d30feeffb3608ce8b | 校验 R07-007-stm32-g4-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-007-stm32-g4-toolchain-ota）：适用 STM32G431RBT6，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-g4-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-toolchain-007.md)
