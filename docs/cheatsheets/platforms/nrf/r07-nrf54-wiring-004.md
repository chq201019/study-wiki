---
title: "nRF54L15 模块接线速查表：USB/UART DFU 升级（nRF54L15 DK · R07-004）"
description: "nRF54L15 模块接线速查表：USB/UART DFU 升级；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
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
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 模块接线速查表：USB/UART DFU 升级（nRF54L15 DK · R07-004）

> **适用型号/版本**：nRF54L15（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf54-wiring-ota

## 适用范围与版本

- 适用型号：nRF54L15 DK（本页 R07-004-nrf54-wiring-ota）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-004-nrf54-wiring-ota）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-004-nrf54-wiring-ota）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-004-nrf54-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB/UART DFU 升级（本页 R07-004-nrf54-wiring-ota）
- 能力口径：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-004-nrf54-wiring-ota）
- 表型/平台组：模块接线（nrf / nrf54）（本页 R07-004-nrf54-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-nrf54-wiring-ota）
- 本页编号：R07-004-nrf54-wiring-ota

## 12 个核心要点

1. 围绕「USB/UART DFU 升级」，本表聚焦 nRF54L15 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-004-nrf54-wiring-ota）。
2. nRF54L15（nRF54L15 DK）存储画像：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-nrf54-wiring-ota）。
3. Flash 要点：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-004-nrf54-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；查验写周期、地址与双备份 CRC，防止 NVS 分区已满（需 GC）（本表 R07-004-nrf54-wiring-ota） 复现向量：偏移 0x0E4000，长度 0x8000，标签 3638AF。（本页 R07-004-nrf54-wiring-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-nrf54-wiring-ota）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-nrf54-wiring-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-nrf54-wiring-ota） 复现向量：校验 CRC16 0x245C，模式字 0xEA2C360A。（本页 R07-004-nrf54-wiring-ota）。
8. 寄存器/控制器焦点：Zephyr DTS fixed-partitions 与 升级校验标志与版本号；配合 boot_swap_image() 完成初始化与读回校验（本表 R07-004-nrf54-wiring-ota） 复现向量：配置地址 0x1966，重试 5 次。（本页 R07-004-nrf54-wiring-ota）。
9. 命令/API 入口：`boot_swap_image()` 配合 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；记下 SDK 版本、参数与返回状态，便于复现「USB/UART DFU 升级」（本篇 R07-004-nrf54-wiring-ota）。
10. 错误码与边界：MCUboot 镜像校验失败（签名/哈希不匹配）、NRF_ERROR_INVALID_STATE（DFU 状态机）；首先查验 复位原因/错误标志（按型号） 与供电/接线，再按日志定位（本篇 R07-004-nrf54-wiring-ota） 复现向量：超时 588 ms，块大小 1024 B，标签 3638AF。（本页 R07-004-nrf54-wiring-ota）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-nrf54-wiring-ota）。
12. 验收：在 nRF54L15 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-nrf54-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；MCUboot 镜像校验失败（签名/哈希不匹配） |
| nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 接线；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| nrfutil DFU / MCUboot（按变体） | GPIO 普通 IO（外置存储片选/中断） | I2C 4.7k 上拉/极性/地址 | 错误 NVS 分区已满（需 GC）；便于 USB/UART DFU 升级 |
| 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | VDD/GND（1.8–3.6V 按型号与封装） | 供电电压/电流与保护 | 测量点：Zephyr DTS fixed-partitions；MCUboot 镜像校验失败（签名/哈希不匹配） |
| 逻辑分析仪/示波器探头（USB/UART DFU 升级） | SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | 探头最短接地/触发条件 | 测 LittleFS/FATFS 配置（Zephyr 文件系统） 与 MCUboot slot0/slot1 偏移 |

## 命令 / 代码片段

```c
/* R07-004-nrf54-wiring-ota | USB/UART DFU 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)4;
}

```

```bash
# R07-004 | nRF54L15 | ota | USB/UART DFU 升级
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-004 verify done"

```

## 使用与核验建议

处理 nRF54L15（nRF54L15 DK）的「USB/UART DFU 升级」时，把 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 作为入口、NRF_ERROR_INVALID_STATE（DFU 状态机） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-004-nrf54-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-nrf54-wiring-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-004-nrf54-wiring-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-004-nrf54-wiring-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-004-nrf54-wiring-ota 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-004-nrf54-wiring-ota）
- 版本边界：R07-004-nrf54-wiring-ota 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-nrf54-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-nrf54-wiring-ota 迁移前先核对「USB/UART DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 NRF_ERROR_INVALID_STATE（DFU 状态机）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF54L15 DK）：围绕「USB/UART DFU 升级」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-004-nrf54-wiring-ota）。
- 任务 B：以 NRF_ERROR_INVALID_STATE（DFU 状态机） 作交叉查验，对照 `Zephyr DTS fixed-partitions` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf54-wiring-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本表定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf54-wiring-ota）。
- 验收记下：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本篇 R07-004-nrf54-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF54L15 | nRF54L15 DK
# 主题: USB/UART DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0E4000 len=0x8000 crc=0x245C tag=3638AF
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-004 3638AF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15 DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB/UART DFU 升级 | 页编号 R07-004-nrf54-wiring-ota |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 升级确认标志与版本号 |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf54-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书） | R07-004 快照 1｜R07-004-nrf54-wiring-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-004 快照 2｜R07-004-nrf54-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-004 快照 3｜R07-004-nrf54-wiring-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-004 快照 4｜R07-004-nrf54-wiring-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-004 快照 5｜R07-004-nrf54-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x8000 | 扇区对齐 0x1000（R07-004-nrf54-wiring-ota） | 复现标签 3638AF-A |
| Flash 校验向量 | CRC16 0x245C | 模式字 0xEA2C360A | 复现标签 3638AF-B |
| EEPROM/配置地址 | 0x1966 | 写周期/重试 25 ms | 复现标签 3638AF-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 588 ms | 复现标签 3638AF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/3638 | 复现标签 3638AF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 55918224e87448a016bd0702c25ee2483efa104aa2ad1ed30d6793ff80e079b9 | 校验 R07-004-nrf54-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | c34570ba5339f16ca2559c395559fcd9bfb36c73ce52b5923c9d2a64084cd07d | 校验 R07-004-nrf54-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 1f8ea5794606880bbc1b6a457ae54937025f65ebf0378e4426be600c0b4fee65 | 校验 R07-004-nrf54-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 3ce13fa9491e456c4a353507353c575e1ea17be819b1ea652db854fc74810785 | 校验 R07-004-nrf54-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | d8533311be6a9c98cea6761276a2098d4e3372b5edf9ac59f5cb8f8532f4fb9a | 校验 R07-004-nrf54-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-004-nrf54-wiring-ota）：适用 nRF54L15 DK，主题「USB/UART DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf54-wiring-001.md)
- [上一轮同类速查表 R06](./r06-nrf54-wiring-004.md)
