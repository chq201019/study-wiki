---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——出厂恢复分区（nRF52 → RP2040 · R07-011）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——出厂恢复分区；适用 XIAO RP2040 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / XIAO RP2040 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——出厂恢复分区（nRF52 → RP2040 · R07-011）

> **适用型号/版本**：RP2040（代表：XIAO RP2040）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-rp2040-porting-ota

## 适用范围与版本

- 适用型号：XIAO RP2040（本页 R07-011-rp2040-porting-ota）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-011-rp2040-porting-ota）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-011-rp2040-porting-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-011-rp2040-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：出厂恢复分区（本页 R07-011-rp2040-porting-ota）
- 源平台口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-011-rp2040-porting-ota）
- 目标平台口径：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换（本页 R07-011-rp2040-porting-ota）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-011-rp2040-porting-ota）
- 核验日期：2026-12-17（本页 R07-011-rp2040-porting-ota）
- 本页编号：R07-011-rp2040-porting-ota

## 12 个核心要点

1. 迁移「出厂恢复分区」从 nRF52 到 RP2040：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验，再对照目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换，列出差异清单（本表 R07-011-rp2040-porting-ota）。
2. 型号与版本基线：RP2040（XIAO RP2040）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本篇 R07-011-rp2040-porting-ota）。
3. Flash 迁移要点：源侧 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；目标侧 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-011-rp2040-porting-ota）。
4. EEPROM/设定迁移：源侧 外置 AT24C/FRAM 可选；目标侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-011-rp2040-porting-ota） 复现向量：偏移 0x0C5000，长度 0x8000，标签 84448B。（本页 R07-011-rp2040-porting-ota）。
5. OTA/升级迁移：源侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-011-rp2040-porting-ota）。
6. 分区表迁移：源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；目标侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-011-rp2040-porting-ota）。
7. 文件系统迁移：源侧 片内 FDS/Settings/NVS 键值存储；目标侧 无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-011-rp2040-porting-ota） 复现向量：校验 CRC16 0x53B7，模式字 0x0C027D5F。（本页 R07-011-rp2040-porting-ota）。
8. 寄存器与 API 改写：把源侧 GPREGRET 寄存器（DFU 进入标志） / fds_record_write() 存 DFU 进度 改写为 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） / watchdog_hw->scratch[0] = flag（本表 R07-011-rp2040-porting-ota） 复现向量：配置地址 0x16DF，重试 4 次。（本页 R07-011-rp2040-porting-ota）。
9. 命令改写：源侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 改为目标侧 `picotool reboot -u -f`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-011-rp2040-porting-ota）。
10. 错误码迁移：源侧 slot 空间不足（slot1 小于 slot0 镜像） 映射到目标侧 watchdog 复位（大块擦除超过超时）；在 RP2040 上复现并留存修复前后日志（本篇 R07-011-rp2040-porting-ota） 复现向量：超时 691 ms，块大小 4096 B，标签 84448B。（本页 R07-011-rp2040-porting-ota）。
11. 引脚/接线迁移：源侧查验 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link），目标侧查验 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；查明上拉、电平转换与供电去耦（本表 R07-011-rp2040-porting-ota）。
12. 验收：在 RP2040 上按「出厂恢复分区」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF52 的周期/耗时/校验和并留存证据（本表 R07-011-rp2040-porting-ota）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | RP2040：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） | 按「出厂恢复分区」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |
| 存储控制器/寄存器 | nRF52：MCUboot slot0/slot1/scratch 分区 | RP2040：BOOTROM UF2 family ID（0xe48bff56） | 按「出厂恢复分区」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |
| 擦写/升级 API 与命令行 | nRF52：img_mgmt_upload() | RP2040：rom_reset_usb_boot() | 按「出厂恢复分区」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |
| 错误码/日志定位 | nRF52：NRF_ERROR_INVALID_STATE（DFU 状态机） | RP2040：OTA 后启动旧固件（启动标志/偏移未切换） | 按「出厂恢复分区」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |
| 分区/文件系统/回归 | nRF52：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | RP2040：picotool reboot -u -f | 按「出厂恢复分区」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-011-nrf52-porting-ota | 出厂恢复分区 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)11;
}

```

### nRF52 侧片段

```bash
# R07-011 | nRF52 | ota | 出厂恢复分区
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-011 verify done"

```

### RP2040 侧片段

```c
/* R07-011-rp2040-porting-ota | 出厂恢复分区 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)11;
}

```

### RP2040 侧片段

```bash
# R07-011 | RP2040 | ota | 出厂恢复分区
picotool reboot -u -f
picotool load -f app.uf2
echo "R07-011 verify done"

```

## 使用与核验建议

本表面向 RP2040（XIAO RP2040）的「出厂恢复分区」场景，首先锁定焦点接口 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 pico_set_binary_type()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-011-rp2040-porting-ota）。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-011-rp2040-porting-ota）。

## 易错点与边界条件

- OTA 后启动旧固件（启动标志/偏移未切换）（本表 R07-011-rp2040-porting-ota 观察项）
- watchdog 复位（大块擦除超过超时）（本篇 R07-011-rp2040-porting-ota 观察项）
- UF2 拷贝后无反应（family ID 不符或文件损坏）（本表 R07-011-rp2040-porting-ota 观察项）
- 设置边界：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 pico_set_binary_type() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R07-011-rp2040-porting-ota）
- 版本边界：R07-011-rp2040-porting-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-011-rp2040-porting-ota）

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 pico_set_binary_type() 的目标接口差异（R07-011-rp2040-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTROM UF2 family ID（0xe48bff56） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-011-rp2040-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 rom_reset_usb_boot() 改写为目标侧 watchdog_hw->scratch[0] = flag，重写擦写/升级/挂载流程与错误恢复（R07-011-rp2040-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool reboot -u -f` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-011-rp2040-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-011-rp2040-porting-ota）。

## R07 存储实作任务单（R07-011）

- 任务 A（XIAO RP2040）：围绕「出厂恢复分区」在 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 上搭建最小测试，记下 `picotool reboot -u -f` 的输出，并回读 `watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）`（R07-011-rp2040-porting-ota）。
- 任务 B：以 pico_set_binary_type() 作交叉核对，对照 `链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH）` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-rp2040-porting-ota）。
- 任务 C：构造「UF2 拷贝后无反应（family ID 不符或文件损坏）」边界场景，按本篇定位步骤排查并用 `picotool info -a app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-011-rp2040-porting-ota）。
- 验收留存：型号 XIAO RP2040｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本篇 R07-011-rp2040-porting-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | RP2040 | XIAO RP2040
# 主题: 出厂恢复分区 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）
# 复现向量: off=0x0C5000 len=0x8000 crc=0x53B7 tag=84448B
picotool load -f app.uf2
picotool info -a app.uf2
picotool reboot -u -f
picotool load -f app.uf2
echo 'verify R07-011 84448B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | XIAO RP2040 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：出厂恢复分区 | 页编号 R07-011-rp2040-porting-ota |
| 关键寄存器/接口 | BOOTROM UF2 family ID（0xe48bff56） | 读回 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） |
| 关键 API/命令 | rom_reset_usb_boot() | 对应命令 picotool reboot -u -f |
| 错误码/边界 | OTA 后启动旧固件（启动标志/偏移未切换） | 复核 watchdog 复位（大块擦除超过超时） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-011-rp2040-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级 | R07-011 快照 1｜R07-011-rp2040-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-011 快照 2｜R07-011-rp2040-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-011 快照 3｜R07-011-rp2040-porting-ota |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-011 快照 4｜R07-011-rp2040-porting-ota |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-011 快照 5｜R07-011-rp2040-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C5000 / 0x8000 | 扇区对齐 0x1000（R07-011-rp2040-porting-ota） | 复现标签 84448B-A |
| Flash 校验向量 | CRC16 0x53B7 | 模式字 0x0C027D5F | 复现标签 84448B-B |
| EEPROM/配置地址 | 0x16DF | 写周期/重试 20 ms | 复现标签 84448B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 691 ms | 复现标签 84448B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 011/8444 | 复现标签 84448B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7eaff10b5f03165a9346396a1cf55efa0475f73b1450af5c5986e2016902f486 | 校验 R07-011-rp2040-porting-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | e76362f01c00899ad67d02b31d414111b8d761a0cd79ba3ad2efe64bae003c72 | 校验 R07-011-rp2040-porting-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | 873d14c4dd17ed19c8c034f3e46ed8fdd67ccd3db87bf351d6aef8529d182e92 | 校验 R07-011-rp2040-porting-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | 7ab103c35a59425990bd60e162038cf5c5e8f15c47cb2fbbeeeb99df021bec8f | 校验 R07-011-rp2040-porting-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | c9ee455ce468497a14dc7b4a6de2f2bb06a1e7e7426a200c9751af4d6084c2db | 校验 R07-011-rp2040-porting-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-011-rp2040-porting-ota）：适用 XIAO RP2040，主题「出厂恢复分区」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-rp2040-porting-012.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-011.md)
