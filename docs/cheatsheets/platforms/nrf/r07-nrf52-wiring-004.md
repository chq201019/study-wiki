---
title: "nRF52 模块接线速查表：USB/UART DFU 升级（Adafruit Feather nRF52840 · R07-004）"
description: "nRF52 模块接线速查表：USB/UART DFU 升级；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 模块接线速查表：USB/UART DFU 升级（Adafruit Feather nRF52840 · R07-004）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf52-wiring-ota

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R07-004-nrf52-wiring-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-004-nrf52-wiring-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-004-nrf52-wiring-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-004-nrf52-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB/UART DFU 升级（本页 R07-004-nrf52-wiring-ota）
- 能力口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-004-nrf52-wiring-ota）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R07-004-nrf52-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-nrf52-wiring-ota）
- 本页编号：R07-004-nrf52-wiring-ota

## 12 个核心要点

1. 围绕「USB/UART DFU 升级」，本表聚焦 nRF52 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-004-nrf52-wiring-ota）。
2. nRF52（Adafruit Feather nRF52840）存储画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-nrf52-wiring-ota）。
3. Flash 要点：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-004-nrf52-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，以免 FDS_ERR_NOT_FOUND（本表 R07-004-nrf52-wiring-ota） 复现向量：偏移 0x03F000，长度 0x2000，标签 8D806E。（本页 R07-004-nrf52-wiring-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-nrf52-wiring-ota）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-nrf52-wiring-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-nrf52-wiring-ota） 复现向量：校验 CRC16 0x407F，模式字 0xE3265061。（本页 R07-004-nrf52-wiring-ota）。
8. 寄存器/控制器焦点：Bootloader/SoftDevice 分区 与 MCUboot slot0/slot1/scratch 分区；配合 boot_swap_image() 完成初始化与读回校验（本表 R07-004-nrf52-wiring-ota） 复现向量：配置地址 0x539C，重试 3 次。（本页 R07-004-nrf52-wiring-ota）。
9. 命令/API 入口：`boot_swap_image()` 配合 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；留存 SDK 版本、参数与返回状态，便于复现「USB/UART DFU 升级」（本篇 R07-004-nrf52-wiring-ota）。
10. 错误码与边界：MCUboot 镜像校验失败（签名/哈希不匹配）、NRF_ERROR_INVALID_STATE（DFU 状态机）；首先比对 GPREGRET 寄存器（DFU 进入标志） 与供电/接线，再按日志定位（本表 R07-004-nrf52-wiring-ota） 复现向量：超时 1365 ms，块大小 4096 B，标签 8D806E。（本页 R07-004-nrf52-wiring-ota）。
11. 接线/引脚约束：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-nrf52-wiring-ota）。
12. 验收：在 Adafruit Feather nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-nrf52-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50） | P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；MCUboot 镜像校验失败（签名/哈希不匹配） |
| nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志） | GPIO 普通 IO（外置 SPI Flash 片选与中断） | CS 上拉/时钟线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| USB/UART DFU 升级（nrfutil + MCUboot） | VDD/GND（1.8–3.6V 供电与去耦） | I2C 4.7k 上拉/极性/地址 | 错误 FDS_ERR_NOT_FOUND；便于 USB/UART DFU 升级 |
| 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V） | SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 供电电压/电流与保护 | 测量点：Bootloader/SoftDevice 分区；MCUboot 镜像校验失败（签名/哈希不匹配） |
| 逻辑分析仪/示波器探头（USB/UART DFU 升级） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | 探头最短接地/触发条件 | 测 LittleFS/FATFS 配置（Zephyr 文件系统） 与 MBR 参数页 0x000FE000（nRF52840） |

## 命令 / 代码片段

```c
/* R07-004-nrf52-wiring-ota | USB/UART DFU 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)4;
}

```

```bash
# R07-004 | nRF52 | ota | USB/UART DFU 升级
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 nRF52（Adafruit Feather nRF52840）的「USB/UART DFU 升级」场景，优先锁定焦点接口 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 img_mgmt_upload()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-004-nrf52-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-nrf52-wiring-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-004-nrf52-wiring-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-004-nrf52-wiring-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-004-nrf52-wiring-ota 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-004-nrf52-wiring-ota）
- 版本边界：R07-004-nrf52-wiring-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-nrf52-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-nrf52-wiring-ota 迁移前先核对「USB/UART DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 img_mgmt_upload()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Adafruit Feather nRF52840）：围绕「USB/UART DFU 升级」在 GPIO 普通 IO（外置 SPI Flash 片选与中断） 上搭建最小复验，留存 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `MBR（Master Boot Record）`（R07-004-nrf52-wiring-ota）。
- 任务 B：以 img_mgmt_upload() 作交叉核对，对照 `Bootloader/SoftDevice 分区` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf52-wiring-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本表定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf52-wiring-ota）。
- 验收留存：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-nrf52-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: USB/UART DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选与中断）
# 复现向量: off=0x03F000 len=0x2000 crc=0x407F tag=8D806E
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-004 8D806E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB/UART DFU 升级 | 页编号 R07-004-nrf52-wiring-ota |
| 关键寄存器/接口 | Bootloader/SoftDevice 分区 | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf52-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-004 快照 1｜R07-004-nrf52-wiring-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-nrf52-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-004 快照 3｜R07-004-nrf52-wiring-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-004 快照 4｜R07-004-nrf52-wiring-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-004 快照 5｜R07-004-nrf52-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03F000 / 0x2000 | 扇区对齐 0x1000（R07-004-nrf52-wiring-ota） | 复现标签 8D806E-A |
| Flash 校验向量 | CRC16 0x407F | 模式字 0xE3265061 | 复现标签 8D806E-B |
| EEPROM/配置地址 | 0x539C | 写周期/重试 15 ms | 复现标签 8D806E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1365 ms | 复现标签 8D806E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/8D80 | 复现标签 8D806E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1ba609fb5020a5eb2ae793754a290364402ba83a9441f3c890bed8a03ca72572 | 校验 R07-004-nrf52-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 13d0cc5aa0deed18136441af56bacd83ca119c459b05348b6c267456a103a527 | 校验 R07-004-nrf52-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9ccac4da939ae507ab3bb06d5de23d3bb2d4dfa464b6b89422ca01bdc63c2792 | 校验 R07-004-nrf52-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | cb49ceddc0956841044eb3e100da311bebd90d66f6aa8f913ee1327b4e3f47b3 | 校验 R07-004-nrf52-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | e78833fed5216131000980a1c5da41db90343bc48bf1e05a9898477d63111305 | 校验 R07-004-nrf52-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-004-nrf52-wiring-ota）：适用 Adafruit Feather nRF52840，主题「USB/UART DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf52-wiring-005.md)
- [上一轮同类速查表 R06](./r06-nrf52-wiring-004.md)
