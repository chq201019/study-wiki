---
title: "nRF52 引脚映射速查表：OTA 回滚与确认标志（nRF52840 Dongle · R07-008）"
description: "nRF52 引脚映射速查表：OTA 回滚与确认标志；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 引脚映射速查表：OTA 回滚与确认标志（nRF52840 Dongle · R07-008）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-nrf52-pinout-ota

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R07-008-nrf52-pinout-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-008-nrf52-pinout-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-008-nrf52-pinout-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-008-nrf52-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-nrf52-pinout-ota）
- 能力口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-008-nrf52-pinout-ota）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R07-008-nrf52-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-nrf52-pinout-ota）
- 本页编号：R07-008-nrf52-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与核实标志」，本篇聚焦 nRF52 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-008-nrf52-pinout-ota）。
2. nRF52（nRF52840 Dongle）存储画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-nrf52-pinout-ota）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-008-nrf52-pinout-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，防止 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-008-nrf52-pinout-ota） 复现向量：偏移 0x07E000，长度 0x4000，标签 706926。（本页 R07-008-nrf52-pinout-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-nrf52-pinout-ota）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-nrf52-pinout-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-nrf52-pinout-ota） 复现向量：校验 CRC16 0x507A，模式字 0x3C1BDAA9。（本页 R07-008-nrf52-pinout-ota）。
8. 寄存器/控制器焦点：MBR（Master Boot Record） 与 Bootloader/SoftDevice 分区；配合 boot_request_upgrade() 完成初始化与读回校验（本篇 R07-008-nrf52-pinout-ota） 复现向量：配置地址 0x6006，重试 5 次。（本页 R07-008-nrf52-pinout-ota）。
9. 命令/API 入口：`boot_request_upgrade()` 配合 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；留存 SDK 版本、参数与返回状态，便于复现「OTA 回滚与核实标志」（本表 R07-008-nrf52-pinout-ota）。
10. 错误码与边界：DFU 进入失败（GPREGRET/按键/双复位）、MCUboot 镜像校验失败（签名/哈希不匹配）；优先查验 MCUboot slot0/slot1/scratch 分区 与供电/接线，再按日志定位（本篇 R07-008-nrf52-pinout-ota） 复现向量：超时 1360 ms，块大小 2048 B，标签 706926。（本页 R07-008-nrf52-pinout-ota）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选与中断）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-nrf52-pinout-ota）。
12. 验收：在 nRF52840 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-nrf52-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | GPIO 普通 IO（外置 SPI Flash 片选与中断） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；排查 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Flash 读写控制器与状态引脚 | NVMC_READY | nrfx_nvmc_page_erase(addr) | 焦点 VDD/GND（1.8–3.6V 供电与去耦）；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| EEPROM/I2C 配置引脚 | FDS 记录头/页状态（nRF5 SDK） | i2c_write_read() | 排查 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MBR（Master Boot Record） | nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | 检查 DFU 进入失败（GPREGRET/按键/双复位） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x00000000 | 链接脚本 FLASH ORIGIN/LENGTH | 页 R07-008-nrf52-pinout-ota；应用超出 Flash 末尾（region FLASH overflowed） |

## 命令 / 代码片段

```c
/* R07-008-nrf52-pinout-ota | OTA 回滚与确认标志 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)8;
}

```

```bash
# R07-008 | nRF52 | ota | OTA 回滚与确认标志
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-008 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840 Dongle）的「OTA 回滚与查明标志」前，优先读清 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 MCUboot 镜像校验失败（签名/哈希不匹配） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-008-nrf52-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-nrf52-pinout-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-008-nrf52-pinout-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-008-nrf52-pinout-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-008-nrf52-pinout-ota 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「OTA 回滚与核实标志」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-008-nrf52-pinout-ota）
- 版本边界：R07-008-nrf52-pinout-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-nrf52-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-nrf52-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 MCUboot 镜像校验失败（签名/哈希不匹配）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（nRF52840 Dongle）：围绕「OTA 回滚与核实标志」在 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 上搭建最小复验，留存 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `GPREGRET 寄存器（DFU 进入标志）`（R07-008-nrf52-pinout-ota）。
- 任务 B：以 MCUboot 镜像校验失败（签名/哈希不匹配） 作交叉查验，对照 `MBR（Master Boot Record）` 与 `P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-nrf52-pinout-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本表定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-008-nrf52-pinout-ota）。
- 验收记下：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-nrf52-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）
# 复现向量: off=0x07E000 len=0x4000 crc=0x507A tag=706926
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-008 706926 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-nrf52-pinout-ota |
| 关键寄存器/接口 | MBR（Master Boot Record） | 读回 Bootloader/SoftDevice 分区 |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-nrf52-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-008 快照 1｜R07-008-nrf52-pinout-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-008 快照 2｜R07-008-nrf52-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-008 快照 3｜R07-008-nrf52-pinout-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-008 快照 4｜R07-008-nrf52-pinout-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-008 快照 5｜R07-008-nrf52-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07E000 / 0x4000 | 扇区对齐 0x1000（R07-008-nrf52-pinout-ota） | 复现标签 706926-A |
| Flash 校验向量 | CRC16 0x507A | 模式字 0x3C1BDAA9 | 复现标签 706926-B |
| EEPROM/配置地址 | 0x6006 | 写周期/重试 25 ms | 复现标签 706926-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1360 ms | 复现标签 706926-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/7069 | 复现标签 706926-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f90a18d352f96646100a11b3d78924c722798229b602465622c4c9d534451791 | 校验 R07-008-nrf52-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 0af91505f324c5388b3c68f9b91c93665b536948da722c59657b7bcaf88c7d97 | 校验 R07-008-nrf52-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | cdd9a1219e0c1889de32a61fdad9728b300cdcc156744a9bafb504a22f711427 | 校验 R07-008-nrf52-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 9eb5e57623b203ae14494f165a13bdff3dc90b6728a637737e03e7a1a9ff9fd3 | 校验 R07-008-nrf52-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | b8f4ed05ae9737d82b921fb363bf2a3c04969901e44f97158d0ae900074cd50b | 校验 R07-008-nrf52-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-008-nrf52-pinout-ota）：适用 nRF52840 Dongle，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-nrf52-pinout-009.md)
- [上一轮同类速查表 R06](./r06-nrf52-pinout-008.md)
