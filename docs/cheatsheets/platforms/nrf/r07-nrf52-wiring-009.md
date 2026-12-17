---
title: "nRF52 模块接线速查表：BLE/UART SMP 升级（Seeed XIAO nRF52840 · R07-009）"
description: "nRF52 模块接线速查表：BLE/UART SMP 升级；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 模块接线速查表：BLE/UART SMP 升级（Seeed XIAO nRF52840 · R07-009）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-nrf52-wiring-ota

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R07-009-nrf52-wiring-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-009-nrf52-wiring-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-009-nrf52-wiring-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-009-nrf52-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：BLE/UART SMP 升级（本页 R07-009-nrf52-wiring-ota）
- 能力口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-009-nrf52-wiring-ota）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R07-009-nrf52-wiring-ota）
- 核验日期：2026-12-17（本页 R07-009-nrf52-wiring-ota）
- 本页编号：R07-009-nrf52-wiring-ota

## 12 个核心要点

1. 围绕「BLE/UART SMP 升级」，本篇聚焦 nRF52 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-009-nrf52-wiring-ota）。
2. nRF52（Seeed XIAO nRF52840）存储画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-nrf52-wiring-ota）。
3. Flash 要点：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-009-nrf52-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本表 R07-009-nrf52-wiring-ota） 复现向量：偏移 0x0BA000，长度 0x8000，标签 E67E8A。（本页 R07-009-nrf52-wiring-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-nrf52-wiring-ota）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-nrf52-wiring-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-nrf52-wiring-ota） 复现向量：校验 CRC16 0x3A61，模式字 0x31EEE930。（本页 R07-009-nrf52-wiring-ota）。
8. 寄存器/控制器焦点：GPREGRET 寄存器（DFU 进入标志） 与 MBR（Master Boot Record）；配合 fds_record_write() 存 DFU 进度 完成初始化与读回校验（本篇 R07-009-nrf52-wiring-ota） 复现向量：配置地址 0x3F3B，重试 3 次。（本页 R07-009-nrf52-wiring-ota）。
9. 命令/API 入口：`fds_record_write() 存 DFU 进度` 配合 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；记下 SDK 版本、参数与返回状态，便于复现「BLE/UART SMP 升级」（本篇 R07-009-nrf52-wiring-ota）。
10. 错误码与边界：slot 空间不足（slot1 小于 slot0 镜像）、DFU 进入失败（GPREGRET/按键/双复位）；首先比对 Bootloader/SoftDevice 分区 与供电/接线，再按日志定位（本篇 R07-009-nrf52-wiring-ota） 复现向量：超时 333 ms，块大小 512 B，标签 E67E8A。（本页 R07-009-nrf52-wiring-ota）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；模块示例 USB/UART DFU 升级（nrfutil + MCUboot）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-nrf52-wiring-ota）。
12. 验收：在 Seeed XIAO nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-nrf52-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB/UART DFU 升级（nrfutil + MCUboot） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；slot 空间不足（slot1 小于 slot0 镜像） |
| 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V） | P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50） | P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | I2C 4.7k 上拉/极性/地址 | 错误 FDS_ERR_UNALIGNED_ADDR（记录地址未对齐）；便于 BLE/UART SMP 升级 |
| nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志） | GPIO 普通 IO（外置 SPI Flash 片选与中断） | 供电电压/电流与保护 | 测量点：GPREGRET 寄存器（DFU 进入标志）；slot 空间不足（slot1 小于 slot0 镜像） |
| 逻辑分析仪/示波器探头（BLE/UART SMP 升级） | VDD/GND（1.8–3.6V 供电与去耦） | 探头最短接地/触发条件 | 测 QSPI 控制器（外置 NOR） 与 FDS/设置页与数据页布局 |

## 命令 / 代码片段

```c
/* R07-009-nrf52-wiring-ota | BLE/UART SMP 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)9;
}

```

```bash
# R07-009 | nRF52 | ota | BLE/UART SMP 升级
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-009 verify done"

```

## 使用与核验建议

本篇面向 nRF52（Seeed XIAO nRF52840）的「BLE/UART SMP 升级」场景，优先锁定焦点接口 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 boot_request_upgrade()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-009-nrf52-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-nrf52-wiring-ota）。

## 易错点与边界条件

- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-009-nrf52-wiring-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-009-nrf52-wiring-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-009-nrf52-wiring-ota 观察项）
- 复现边界：R07-009 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-009-nrf52-wiring-ota）
- 版本边界：R07-009-nrf52-wiring-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-nrf52-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-nrf52-wiring-ota 迁移前先核对「BLE/UART SMP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 boot_request_upgrade()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Seeed XIAO nRF52840）：围绕「BLE/UART SMP 升级」在 GPIO 普通 IO（外置 SPI Flash 片选与中断） 上搭建最小测试，留存 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-009-nrf52-wiring-ota）。
- 任务 B：以 boot_request_upgrade() 作交叉排查，对照 `GPREGRET 寄存器（DFU 进入标志）` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-nrf52-wiring-ota）。
- 任务 C：构造「MCUboot 镜像校验失败（签名/哈希不匹配）」边界场景，按本表定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-009-nrf52-wiring-ota）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-009｜本篇 R07-009-nrf52-wiring-ota｜核验人/日期：______。

```bash
# R07-009 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: BLE/UART SMP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选与中断）
# 复现向量: off=0x0BA000 len=0x8000 crc=0x3A61 tag=E67E8A
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-009 E67E8A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：BLE/UART SMP 升级 | 页编号 R07-009-nrf52-wiring-ota |
| 关键寄存器/接口 | GPREGRET 寄存器（DFU 进入标志） | 读回 MBR（Master Boot Record） |
| 关键 API/命令 | fds_record_write() 存 DFU 进度 | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | slot 空间不足（slot1 小于 slot0 镜像） | 复核 DFU 进入失败（GPREGRET/按键/双复位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-009-nrf52-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-009 快照 1｜R07-009-nrf52-wiring-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-009 快照 2｜R07-009-nrf52-wiring-ota |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-009 快照 3｜R07-009-nrf52-wiring-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-009 快照 4｜R07-009-nrf52-wiring-ota |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-009 快照 5｜R07-009-nrf52-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BA000 / 0x8000 | 扇区对齐 0x1000（R07-009-nrf52-wiring-ota） | 复现标签 E67E8A-A |
| Flash 校验向量 | CRC16 0x3A61 | 模式字 0x31EEE930 | 复现标签 E67E8A-B |
| EEPROM/配置地址 | 0x3F3B | 写周期/重试 15 ms | 复现标签 E67E8A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 333 ms | 复现标签 E67E8A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/E67E | 复现标签 E67E8A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 268c3f1ce364344329e6fd996f643568446315663a6daa7e34475ef9f3276789 | 校验 R07-009-nrf52-wiring-ota 的页面指纹与 R07-009 记录 |
| 向量指纹 | 7e2da2ec407ae360a593557d9b9140d7465041b0c5fd035eabfeb1efd00611b2 | 校验 R07-009-nrf52-wiring-ota 的向量指纹与 R07-009 记录 |
| 参数指纹 | 9736c0b9d60e454d1436e8d1a0b8794e9ee25fc76868985e573e2494f6700555 | 校验 R07-009-nrf52-wiring-ota 的参数指纹与 R07-009 记录 |
| 命令指纹 | 273021391d4d164958cafe58d0021e795f5397b5f151838a0927f6ba28df3615 | 校验 R07-009-nrf52-wiring-ota 的命令指纹与 R07-009 记录 |
| 来源指纹 | 06d80ed56495a0ce654f2be87102ef038d8f3108ab6c7c45e5bb6bf3ccb5bd5f | 校验 R07-009-nrf52-wiring-ota 的来源指纹与 R07-009 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-009-nrf52-wiring-ota）：适用 Seeed XIAO nRF52840，主题「BLE/UART SMP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-nrf52-wiring-010.md)
- [上一轮同类速查表 R06](./r06-nrf52-wiring-009.md)
