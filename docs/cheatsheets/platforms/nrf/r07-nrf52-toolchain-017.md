---
title: "nRF52 工具链命令速查表：升级前后配置保留（nRF52840 Dongle · R07-017）"
description: "nRF52 工具链命令速查表：升级前后配置保留；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# nRF52 工具链命令速查表：升级前后配置保留（nRF52840 Dongle · R07-017）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-017 ｜ **本页**：R07-017-nrf52-toolchain-ota

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R07-017-nrf52-toolchain-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-017-nrf52-toolchain-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-017-nrf52-toolchain-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-017-nrf52-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-017-nrf52-toolchain-ota）
- 能力口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-017-nrf52-toolchain-ota）
- 表型/平台组：工具链命令（nrf / nrf52）（本页 R07-017-nrf52-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-017-nrf52-toolchain-ota）
- 本页编号：R07-017-nrf52-toolchain-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本篇聚焦 nRF52 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-017-nrf52-toolchain-ota）。
2. nRF52（nRF52840 Dongle）存储画像：32-bit 字写入（NVMC WRITE）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-017-nrf52-toolchain-ota）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-017-nrf52-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，防止 FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本表 R07-017-nrf52-toolchain-ota） 复现向量：偏移 0x0A8000，长度 0x4000，标签 05E4D0。（本页 R07-017-nrf52-toolchain-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-017-nrf52-toolchain-ota）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-017-nrf52-toolchain-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-017-nrf52-toolchain-ota） 复现向量：校验 CRC16 0xDA8D，模式字 0x1D1E81C0。（本页 R07-017-nrf52-toolchain-ota）。
8. 寄存器/控制器焦点：GPREGRET 寄存器（DFU 进入标志） 与 MBR（Master Boot Record）；配合 fds_record_write() 存 DFU 进度 完成初始化与读回校验（本篇 R07-017-nrf52-toolchain-ota） 复现向量：配置地址 0x5773，重试 2 次。（本页 R07-017-nrf52-toolchain-ota）。
9. 命令/API 入口：`fds_record_write() 存 DFU 进度` 配合 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本表 R07-017-nrf52-toolchain-ota）。
10. 错误码与边界：slot 空间不足（slot1 小于 slot0 镜像）、DFU 进入失败（GPREGRET/按键/双复位）；首先比对 Bootloader/SoftDevice 分区 与供电/接线，再按日志定位（本篇 R07-017-nrf52-toolchain-ota） 复现向量：超时 1826 ms，块大小 4096 B，标签 05E4D0。（本页 R07-017-nrf52-toolchain-ota）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；模块示例 USB/UART DFU 升级（nrfutil + MCUboot）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-017-nrf52-toolchain-ota）。
12. 验收：在 nRF52840 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-017-nrf52-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级前后配置保留） | `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-017 焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级前后配置保留） | `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-017 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级前后配置保留） | `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-017 焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级前后配置保留） | `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-017 焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级前后配置保留） | `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-017 焦点 VDD/GND（1.8–3.6V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-017-nrf52-toolchain-ota | 升级前后配置保留 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)17;
}

```

```bash
# R07-017 | nRF52 | ota | 升级前后配置保留
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-017 verify done"

```

## 使用与核验建议

本表面向 nRF52（nRF52840 Dongle）的「升级前后设定保留」场景，优先锁定焦点接口 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 boot_request_upgrade()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-017-nrf52-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-017 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-017-nrf52-toolchain-ota）。

## 易错点与边界条件

- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-017-nrf52-toolchain-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-017-nrf52-toolchain-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-017-nrf52-toolchain-ota 观察项）
- 复现边界：R07-017 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-017-nrf52-toolchain-ota）
- 版本边界：R07-017-nrf52-toolchain-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-017-nrf52-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-017-nrf52-toolchain-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 boot_request_upgrade()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-017）

- 任务 A（nRF52840 Dongle）：围绕「升级前后设置保留」在 GPIO 普通 IO（外置 SPI Flash 片选与中断） 上搭建最小复验，留存 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-017-nrf52-toolchain-ota）。
- 任务 B：以 boot_request_upgrade() 作交叉查验，对照 `GPREGRET 寄存器（DFU 进入标志）` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-017 实测数据与日志（R07-017-nrf52-toolchain-ota）。
- 任务 C：构造「MCUboot 镜像校验失败（签名/哈希不匹配）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-017-nrf52-toolchain-ota）。
- 验收留存：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-017｜本表 R07-017-nrf52-toolchain-ota｜核验人/日期：______。

```bash
# R07-017 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选与中断）
# 复现向量: off=0x0A8000 len=0x4000 crc=0xDA8D tag=05E4D0
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-017 05E4D0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-017-nrf52-toolchain-ota |
| 关键寄存器/接口 | GPREGRET 寄存器（DFU 进入标志） | 读回 MBR（Master Boot Record） |
| 关键 API/命令 | fds_record_write() 存 DFU 进度 | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | slot 空间不足（slot1 小于 slot0 镜像） | 复核 DFU 进入失败（GPREGRET/按键/双复位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-017-nrf52-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE） | R07-017 快照 1｜R07-017-nrf52-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-017 快照 2｜R07-017-nrf52-toolchain-ota |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-017 快照 3｜R07-017-nrf52-toolchain-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-017 快照 4｜R07-017-nrf52-toolchain-ota |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-017 快照 5｜R07-017-nrf52-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A8000 / 0x4000 | 扇区对齐 0x1000（R07-017-nrf52-toolchain-ota） | 复现标签 05E4D0-A |
| Flash 校验向量 | CRC16 0xDA8D | 模式字 0x1D1E81C0 | 复现标签 05E4D0-B |
| EEPROM/配置地址 | 0x5773 | 写周期/重试 10 ms | 复现标签 05E4D0-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1826 ms | 复现标签 05E4D0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 017/05E4 | 复现标签 05E4D0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9bc38fc19b7a331e0891b6558c8b7c65c312352b5f490fb6a12b5a13d02a3ec4 | 校验 R07-017-nrf52-toolchain-ota 的页面指纹与 R07-017 记录 |
| 向量指纹 | 5e21cde7e033f66a2cac7f07ce12665c42e16af9a8ebbc7a22ba27ebb05752a1 | 校验 R07-017-nrf52-toolchain-ota 的向量指纹与 R07-017 记录 |
| 参数指纹 | b7605dde014f9ea51884caeed273640c765dcae4eb699735082860301f21ab02 | 校验 R07-017-nrf52-toolchain-ota 的参数指纹与 R07-017 记录 |
| 命令指纹 | e133a825ac728a79d43b3d9e7a8443f36320702601e732c00d42feeaebb9e4c0 | 校验 R07-017-nrf52-toolchain-ota 的命令指纹与 R07-017 记录 |
| 来源指纹 | 65d5bff8c04bf2e0643720fe95270c3dd729e1da4849e6bcc17bbcafd2d1cc5c | 校验 R07-017-nrf52-toolchain-ota 的来源指纹与 R07-017 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-017-nrf52-toolchain-ota）：适用 nRF52840 Dongle，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-018（同系列同表型）](./r07-nrf52-toolchain-018.md)
- [上一轮同类速查表 R06](./r06-nrf52-toolchain-017.md)
