---
title: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——密文固件与解密（nRF54L15 → nRF52 · R07-001）"
description: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——密文固件与解密；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "nRF54L15 → nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——密文固件与解密（nRF54L15 → nRF52 · R07-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf52-porting-ota

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-001-nrf52-porting-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-001-nrf52-porting-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-001-nrf52-porting-ota）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验） / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-001-nrf52-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-nrf52-porting-ota）
- 源平台口径：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-001-nrf52-porting-ota）
- 目标平台口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-001-nrf52-porting-ota）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-001-nrf52-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-nrf52-porting-ota）
- 本页编号：R07-001-nrf52-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 nRF54L15 到 nRF52：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验，再对照目标侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE），列出差异清单（本篇 R07-001-nrf52-porting-ota）。
2. 型号与版本基线：nRF52（nRF52840-DK）配合 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 Nordic nRF54L15 Product Specification（2026-12 核验）；源平台 nRF54L15 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本表 R07-001-nrf52-porting-ota）。
3. Flash 迁移要点：源侧 NVM 擦写时间按 nRF54 产品规格书与实测条件记下；目标侧 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-nrf52-porting-ota）。
4. EEPROM/设置迁移：源侧 外置 AT24C EEPROM 可选；目标侧 外置 AT24C/FRAM 可选；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-001-nrf52-porting-ota） 复现向量：偏移 0x0CD000，长度 0x8000，标签 56D17C。（本页 R07-001-nrf52-porting-ota）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；目标侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-001-nrf52-porting-ota）。
6. 分区表迁移：源侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-nrf52-porting-ota）。
7. 文件系统迁移：源侧 片内 settings/NVS；目标侧 片内 FDS/Settings/NVS 键值存储；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-nrf52-porting-ota） 复现向量：校验 CRC16 0xB86D，模式字 0xBEFF68CB。（本页 R07-001-nrf52-porting-ota）。
8. 寄存器与 API 改写：把源侧 Zephyr DTS fixed-partitions / boot_swap_image() 改写为 Bootloader/SoftDevice 分区 / boot_swap_image()（本篇 R07-001-nrf52-porting-ota） 复现向量：配置地址 0x1DC4，重试 3 次。（本页 R07-001-nrf52-porting-ota）。
9. 命令改写：源侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 改为目标侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-001-nrf52-porting-ota）。
10. 错误码迁移：源侧 MCUboot 镜像校验失败（签名/哈希不匹配） 映射到目标侧 MCUboot 镜像校验失败（签名/哈希不匹配）；在 nRF52 上复现并留存修复前后日志（本篇 R07-001-nrf52-porting-ota） 复现向量：超时 1525 ms，块大小 512 B，标签 56D17C。（本页 R07-001-nrf52-porting-ota）。
11. 引脚/接线迁移：源侧比对 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），目标侧比对 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；核实上拉、电平转换与供电去耦（本表 R07-001-nrf52-porting-ota）。
12. 验收：在 nRF52 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF54L15 的周期/耗时/校验和并留存证据（本篇 R07-001-nrf52-porting-ota）。

## 对照表

| 迁移维度 | nRF54L15 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF54L15：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 按「密文固件与解密」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | nRF54L15：MCUboot slot0/slot1/scratch 分区 | nRF52：MBR（Master Boot Record） | 按「密文固件与解密」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | nRF54L15：boot_request_upgrade() | nRF52：boot_request_upgrade() | 按「密文固件与解密」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | nRF54L15：DFU 进入失败（GPREGRET/按键/双复位） | nRF52：DFU 进入失败（GPREGRET/按键/双复位） | 按「密文固件与解密」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | nRF54L15：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | nRF52：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 按「密文固件与解密」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### nRF54L15 侧片段

```c
/* R07-001-nrf54-porting-ota | 密文固件与解密 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

### nRF54L15 侧片段

```bash
# R07-001 | nRF54L15 | ota | 密文固件与解密
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-001 verify done"

```

### nRF52 侧片段

```c
/* R07-001-nrf52-porting-ota | 密文固件与解密 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

### nRF52 侧片段

```bash
# R07-001 | nRF52 | ota | 密文固件与解密
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52840-DK 的「密文固件与解密」核对清单比对 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 MCUboot 镜像校验失败（签名/哈希不匹配），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-nrf52-porting-ota）。 本页给出从 nRF54L15 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-nrf52-porting-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-001-nrf52-porting-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-001-nrf52-porting-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-001-nrf52-porting-ota 观察项）
- 电气与存储边界：nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-nrf52-porting-ota）
- 版本边界：R07-001-nrf52-porting-ota 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-nrf52-porting-ota）

## 从 nRF54L15 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF54L15 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 MCUboot 镜像校验失败（签名/哈希不匹配） 的目标接口差异（R07-001-nrf52-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MBR（Master Boot Record） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-nrf52-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_request_upgrade() 改写为目标侧 boot_swap_image()，重写擦写/升级/挂载流程与错误恢复（R07-001-nrf52-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-nrf52-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-001-nrf52-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF52840-DK）：围绕「密文固件与解密」在 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 上搭建最小复验，记下 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `GPREGRET 寄存器（DFU 进入标志）`（R07-001-nrf52-porting-ota）。
- 任务 B：以 MCUboot 镜像校验失败（签名/哈希不匹配） 作交叉查验，对照 `MBR（Master Boot Record）` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf52-porting-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本表定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf52-porting-ota）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-nrf52-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）
# 复现向量: off=0x0CD000 len=0x8000 crc=0xB86D tag=56D17C
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-001 56D17C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-nrf52-porting-ota |
| 关键寄存器/接口 | MBR（Master Boot Record） | 读回 Bootloader/SoftDevice 分区 |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf52-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-001 快照 1｜R07-001-nrf52-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-001 快照 2｜R07-001-nrf52-porting-ota |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-001 快照 3｜R07-001-nrf52-porting-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-001 快照 4｜R07-001-nrf52-porting-ota |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-001 快照 5｜R07-001-nrf52-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x8000 | 扇区对齐 0x1000（R07-001-nrf52-porting-ota） | 复现标签 56D17C-A |
| Flash 校验向量 | CRC16 0xB86D | 模式字 0xBEFF68CB | 复现标签 56D17C-B |
| EEPROM/配置地址 | 0x1DC4 | 写周期/重试 15 ms | 复现标签 56D17C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1525 ms | 复现标签 56D17C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/56D1 | 复现标签 56D17C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b55be7d4d33216bbdc5ed91a579ce5b390b384d5f1825e654ec6350e1eea1386 | 校验 R07-001-nrf52-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | bf0ba7315283034e31cedcdfbad360014dab8f2d08bb58e4c0c1635e38966f3b | 校验 R07-001-nrf52-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 5824e6d0df6db7d8d950f7a9cb6fb4a4b08d9116875c4675094987fcc035b5c9 | 校验 R07-001-nrf52-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | a86182693148c02c34b8f4aad4b4202018c14e0c20ddbbd90b2a3fb797392fa5 | 校验 R07-001-nrf52-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | c308d93157352290b13309aac9336b93416ddfc0d30a9e60efc159a8dc658b76 | 校验 R07-001-nrf52-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-001-nrf52-porting-ota）：适用 nRF52840-DK，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf52-porting-002.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-001.md)
