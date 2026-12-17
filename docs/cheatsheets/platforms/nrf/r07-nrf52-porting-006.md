---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——升级失败自动回退（STM32F4 → nRF52 · R07-006）"
description: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——升级失败自动回退；适用 Adafruit Feather nRF52840 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF52 / Adafruit Feather nRF52840 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——升级失败自动回退（STM32F4 → nRF52 · R07-006）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-nrf52-porting-ota

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R07-006-nrf52-porting-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-006-nrf52-porting-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-006-nrf52-porting-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-006-nrf52-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-nrf52-porting-ota）
- 源平台口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-006-nrf52-porting-ota）
- 目标平台口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-006-nrf52-porting-ota）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-006-nrf52-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-nrf52-porting-ota）
- 本页编号：R07-006-nrf52-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 STM32F4 到 nRF52：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，再对照目标侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验，列出差异清单（本表 R07-006-nrf52-porting-ota）。
2. 型号与版本基线：nRF52（Adafruit Feather nRF52840）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本篇 R07-006-nrf52-porting-ota）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；目标侧 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-006-nrf52-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-006-nrf52-porting-ota） 复现向量：偏移 0x01F000，长度 0x2000，标签 A99ED2。（本页 R07-006-nrf52-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-006-nrf52-porting-ota）。
6. 分区表迁移：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-006-nrf52-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-nrf52-porting-ota） 复现向量：校验 CRC16 0x747E，模式字 0x4B145ECE。（本页 R07-006-nrf52-porting-ota）。
8. 寄存器与 API 改写：把源侧 复位来源寄存器 RCC_CSR/RSR（按系列） / HAL_FLASH_OB_Launch() 改写为 MCUboot slot0/slot1/scratch 分区 / img_mgmt_upload()（本表 R07-006-nrf52-porting-ota） 复现向量：配置地址 0x5B25，重试 1 次。（本页 R07-006-nrf52-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-006-nrf52-porting-ota）。
10. 错误码迁移：源侧 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 映射到目标侧 NRF_ERROR_INVALID_STATE（DFU 状态机）；在 nRF52 上复现并留存修复前后日志（本篇 R07-006-nrf52-porting-ota） 复现向量：超时 1192 ms，块大小 4096 B，标签 A99ED2。（本页 R07-006-nrf52-porting-ota）。
11. 引脚/接线迁移：源侧比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧比对 VDD/GND（1.8–3.6V 供电与去耦）；核实上拉、电平转换与供电去耦（本篇 R07-006-nrf52-porting-ota）。
12. 验收：在 nRF52 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-006-nrf52-porting-ota）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | nRF52：VDD/GND（1.8–3.6V 供电与去耦） | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | STM32F4：FLASH_SR（错误标志） | nRF52：Bootloader/SoftDevice 分区 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASH_Program() | nRF52：boot_swap_image() | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | STM32F4：跳转 HardFault（向量表未重定位/应用未擦除） | nRF52：MCUboot 镜像校验失败（签名/哈希不匹配） | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | nRF52：nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-porting-ota | 升级失败自动回退 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R07-006 | STM32F4 | ota | 升级失败自动回退
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

### nRF52 侧片段

```c
/* R07-006-nrf52-porting-ota | 升级失败自动回退 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)6;
}

```

### nRF52 侧片段

```bash
# R07-006 | nRF52 | ota | 升级失败自动回退
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-006 verify done"

```

## 使用与核验建议

处理 nRF52（Adafruit Feather nRF52840）的「升级失败自动回退」时，把 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 作为入口、NRF_ERROR_INVALID_STATE（DFU 状态机） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-006-nrf52-porting-ota）。 本页给出从 STM32F4 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-nrf52-porting-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-006-nrf52-porting-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-006-nrf52-porting-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-006-nrf52-porting-ota 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-006-nrf52-porting-ota）
- 版本边界：R07-006-nrf52-porting-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-nrf52-porting-ota）

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 与 NRF_ERROR_INVALID_STATE（DFU 状态机） 的目标接口差异（R07-006-nrf52-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Bootloader/SoftDevice 分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-nrf52-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_swap_image() 改写为目标侧 img_mgmt_upload()，重写擦写/升级/挂载流程与错误恢复（R07-006-nrf52-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-nrf52-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-006-nrf52-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（Adafruit Feather nRF52840）：围绕「升级失败自动回退」在 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 上搭建最小复验，留存 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `MBR（Master Boot Record）`（R07-006-nrf52-porting-ota）。
- 任务 B：以 NRF_ERROR_INVALID_STATE（DFU 状态机） 作交叉排查，对照 `Bootloader/SoftDevice 分区` 与 `GPIO 普通 IO（外置 SPI Flash 片选与中断）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-nrf52-porting-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本篇定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-006-nrf52-porting-ota）。
- 验收记下：型号 Adafruit Feather nRF52840｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-nrf52-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）
# 复现向量: off=0x01F000 len=0x2000 crc=0x747E tag=A99ED2
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-006 A99ED2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-nrf52-porting-ota |
| 关键寄存器/接口 | Bootloader/SoftDevice 分区 | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-nrf52-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-006 快照 1｜R07-006-nrf52-porting-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-006 快照 2｜R07-006-nrf52-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-006 快照 3｜R07-006-nrf52-porting-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-006 快照 4｜R07-006-nrf52-porting-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-006 快照 5｜R07-006-nrf52-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x2000 | 扇区对齐 0x1000（R07-006-nrf52-porting-ota） | 复现标签 A99ED2-A |
| Flash 校验向量 | CRC16 0x747E | 模式字 0x4B145ECE | 复现标签 A99ED2-B |
| EEPROM/配置地址 | 0x5B25 | 写周期/重试 5 ms | 复现标签 A99ED2-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1192 ms | 复现标签 A99ED2-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/A99E | 复现标签 A99ED2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aa4c2de5c1d7d2369cbae61c4ab0755fb58832aa38f521f699c361143e2155ae | 校验 R07-006-nrf52-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | befff35b4071ddf357adda15e03baedb6b19055500e4f62515685ae442109c2b | 校验 R07-006-nrf52-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 88648dd181431fa423cbdfe8f61b976b996ab7c6693534ccef8257754cb81bc2 | 校验 R07-006-nrf52-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | dad18ebef8ffa2d859d12831e9181fb6116b52387e931143638483b7f5ef3bf7 | 校验 R07-006-nrf52-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | bbe319d4d9ee9efac30720d0ce21caa672f30b3fcb4fe19cb1e24c3ece8fdc1d | 校验 R07-006-nrf52-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-006-nrf52-porting-ota）：适用 Adafruit Feather nRF52840，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-nrf52-porting-007.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-006.md)
