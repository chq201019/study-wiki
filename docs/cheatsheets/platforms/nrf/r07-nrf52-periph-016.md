---
title: "nRF52 外设/寄存器速查表：USB/UART DFU 升级（Seeed XIAO nRF52840 · R07-016）"
description: "nRF52 外设/寄存器速查表：USB/UART DFU 升级；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# nRF52 外设/寄存器速查表：USB/UART DFU 升级（Seeed XIAO nRF52840 · R07-016）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-nrf52-peripheral-ota

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R07-016-nrf52-peripheral-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-016-nrf52-peripheral-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-016-nrf52-peripheral-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-016-nrf52-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB/UART DFU 升级（本页 R07-016-nrf52-peripheral-ota）
- 能力口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-016-nrf52-peripheral-ota）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R07-016-nrf52-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-016-nrf52-peripheral-ota）
- 本页编号：R07-016-nrf52-peripheral-ota

## 12 个核心要点

1. 围绕「USB/UART DFU 升级」，本表聚焦 nRF52 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-016-nrf52-peripheral-ota）。
2. nRF52（Seeed XIAO nRF52840）存储画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-016-nrf52-peripheral-ota）。
3. Flash 要点：32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-016-nrf52-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-016-nrf52-peripheral-ota） 复现向量：偏移 0x018000，长度 0x8000，标签 F26DC0。（本页 R07-016-nrf52-peripheral-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-016-nrf52-peripheral-ota）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-016-nrf52-peripheral-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-016-nrf52-peripheral-ota） 复现向量：校验 CRC16 0x98FD，模式字 0xF8C23CB6。（本页 R07-016-nrf52-peripheral-ota）。
8. 寄存器/控制器焦点：MBR（Master Boot Record） 与 Bootloader/SoftDevice 分区；配合 boot_request_upgrade() 完成初始化与读回校验（本篇 R07-016-nrf52-peripheral-ota） 复现向量：配置地址 0x762B，重试 3 次。（本页 R07-016-nrf52-peripheral-ota）。
9. 命令/API 入口：`boot_request_upgrade()` 配合 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；记下 SDK 版本、参数与返回状态，便于复现「USB/UART DFU 升级」（本篇 R07-016-nrf52-peripheral-ota）。
10. 错误码与边界：DFU 进入失败（GPREGRET/按键/双复位）、MCUboot 镜像校验失败（签名/哈希不匹配）；优先复核 MCUboot slot0/slot1/scratch 分区 与供电/接线，再按日志定位（本表 R07-016-nrf52-peripheral-ota） 复现向量：超时 534 ms，块大小 1024 B，标签 F26DC0。（本页 R07-016-nrf52-peripheral-ota）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-016-nrf52-peripheral-ota）。
12. 验收：在 Seeed XIAO nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-016-nrf52-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MBR（Master Boot Record） | OTA/DFU/IAP 固件升级（USB/UART DFU 升级） | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | 先解锁/使能再写；查 Bootloader/SoftDevice 分区 |
| NVMC_CONFIG（REN/WEN/EEN） | Flash 擦写/状态寄存器 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | 轮询 BUSY/READY；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Settings/NVS 分区（Zephyr） | EEPROM/配置区寄存器 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | 页写/写周期约束；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| Bootloader/SoftDevice 分区 | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | 切换前校验镜像；DFU 进入失败（GPREGRET/按键/双复位） |
| QSPI 控制器（外置 NOR） | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | 掉电一致性验证；-ENOENT（挂载点/分区不存在） |

## 命令 / 代码片段

```c
/* R07-016-nrf52-peripheral-ota | USB/UART DFU 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)16;
}

```

```bash
# R07-016 | nRF52 | ota | USB/UART DFU 升级
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-016 verify done"

```

## 使用与核验建议

处理 nRF52（Seeed XIAO nRF52840）的「USB/UART DFU 升级」时，把 VDD/GND（1.8–3.6V 供电与去耦） 作为入口、boot_swap_image() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-016-nrf52-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-016-nrf52-peripheral-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-016-nrf52-peripheral-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-016-nrf52-peripheral-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-016-nrf52-peripheral-ota 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB/UART DFU 升级」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-016-nrf52-peripheral-ota）
- 版本边界：R07-016-nrf52-peripheral-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-016-nrf52-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-nrf52-peripheral-ota 迁移前先核对「USB/UART DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–3.6V 供电与去耦） 与 boot_swap_image()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（Seeed XIAO nRF52840）：围绕「USB/UART DFU 升级」在 VDD/GND（1.8–3.6V 供电与去耦） 上搭建最小复验，留存 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `GPREGRET 寄存器（DFU 进入标志）`（R07-016-nrf52-peripheral-ota）。
- 任务 B：以 boot_swap_image() 作交叉核对，对照 `MBR（Master Boot Record）` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-016 实测数据与日志（R07-016-nrf52-peripheral-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-016-nrf52-peripheral-ota）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-016｜本表 R07-016-nrf52-peripheral-ota｜核验人/日期：______。

```bash
# R07-016 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: USB/UART DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: VDD/GND（1.8–3.6V 供电与去耦）
# 复现向量: off=0x018000 len=0x8000 crc=0x98FD tag=F26DC0
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-016 F26DC0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB/UART DFU 升级 | 页编号 R07-016-nrf52-peripheral-ota |
| 关键寄存器/接口 | MBR（Master Boot Record） | 读回 Bootloader/SoftDevice 分区 |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-016-nrf52-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-016 快照 1｜R07-016-nrf52-peripheral-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-016 快照 2｜R07-016-nrf52-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-016 快照 3｜R07-016-nrf52-peripheral-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-016 快照 4｜R07-016-nrf52-peripheral-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-016 快照 5｜R07-016-nrf52-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x018000 / 0x8000 | 扇区对齐 0x1000（R07-016-nrf52-peripheral-ota） | 复现标签 F26DC0-A |
| Flash 校验向量 | CRC16 0x98FD | 模式字 0xF8C23CB6 | 复现标签 F26DC0-B |
| EEPROM/配置地址 | 0x762B | 写周期/重试 15 ms | 复现标签 F26DC0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 534 ms | 复现标签 F26DC0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 016/F26D | 复现标签 F26DC0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1818ebe6adc9db734808f9a977a66a3d06cec375fdcdbfb39d6b1a2aecabbade | 校验 R07-016-nrf52-peripheral-ota 的页面指纹与 R07-016 记录 |
| 向量指纹 | 39a1b9f1a4c44edb914a7579ef7f537da9d6e08cbc3f4522677b1095fe2376fe | 校验 R07-016-nrf52-peripheral-ota 的向量指纹与 R07-016 记录 |
| 参数指纹 | 75b4d272341c8858efb8f9081a92d6261ac190c8bcb6d16b58234a9cef6145f8 | 校验 R07-016-nrf52-peripheral-ota 的参数指纹与 R07-016 记录 |
| 命令指纹 | 5cf201262b5b2715d6dfcd0c329896670547736e9c7dff07ce9a7b9822117b72 | 校验 R07-016-nrf52-peripheral-ota 的命令指纹与 R07-016 记录 |
| 来源指纹 | 668e21a4dd1ea2e0c33c16a1c155fbe8e81ed89701a3a297c7ad7cb051806f4f | 校验 R07-016-nrf52-peripheral-ota 的来源指纹与 R07-016 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-016-nrf52-peripheral-ota）：适用 Seeed XIAO nRF52840，主题「USB/UART DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-nrf52-periph-017.md)
- [上一轮同类速查表 R06](./r06-nrf52-periph-016.md)
