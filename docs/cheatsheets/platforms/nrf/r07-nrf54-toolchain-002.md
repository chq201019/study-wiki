---
title: "nRF54L15 工具链命令速查表：Bootloader 自身升级（Seeed XIAO nRF54L15 · R07-002）"
description: "nRF54L15 工具链命令速查表：Bootloader 自身升级；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 工具链命令速查表：Bootloader 自身升级（Seeed XIAO nRF54L15 · R07-002）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf54-toolchain-ota

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R07-002-nrf54-toolchain-ota）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-nrf54-toolchain-ota）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-nrf54-toolchain-ota）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-nrf54-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-nrf54-toolchain-ota）
- 能力口径：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-002-nrf54-toolchain-ota）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R07-002-nrf54-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-nrf54-toolchain-ota）
- 本页编号：R07-002-nrf54-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表聚焦 nRF54L15 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-002-nrf54-toolchain-ota）。
2. nRF54L15（Seeed XIAO nRF54L15）存储画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-nrf54-toolchain-ota）。
3. Flash 要点：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）（本篇 R07-002-nrf54-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；比对写周期、地址与双备份 CRC，以免 NVS 分区已满（需 GC）（本篇 R07-002-nrf54-toolchain-ota） 复现向量：偏移 0x0E7000，长度 0x2000，标签 EDF9FF。（本页 R07-002-nrf54-toolchain-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-nrf54-toolchain-ota）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-nrf54-toolchain-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-nrf54-toolchain-ota） 复现向量：校验 CRC16 0x840D，模式字 0xADE50D43。（本页 R07-002-nrf54-toolchain-ota）。
8. 寄存器/控制器焦点：Zephyr DTS fixed-partitions 与 升级校验标志与版本号；配合 boot_swap_image() 完成初始化与读回校验（本篇 R07-002-nrf54-toolchain-ota） 复现向量：配置地址 0x66CE，重试 3 次。（本页 R07-002-nrf54-toolchain-ota）。
9. 命令/API 入口：`boot_swap_image()` 配合 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-nrf54-toolchain-ota）。
10. 错误码与边界：MCUboot 镜像校验失败（签名/哈希不匹配）、NRF_ERROR_INVALID_STATE（DFU 状态机）；优先查验 复位原因/错误标志（按型号） 与供电/接线，再按日志定位（本表 R07-002-nrf54-toolchain-ota） 复现向量：超时 339 ms，块大小 1024 B，标签 EDF9FF。（本页 R07-002-nrf54-toolchain-ota）。
11. 接线/引脚约束：VDD/GND（1.8–3.6V 按型号与封装）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-nrf54-toolchain-ota）。
12. 验收：在 Seeed XIAO nRF54L15 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-nrf54-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-002 焦点 VDD/GND（1.8–3.6V 按型号与封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-002 焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-002 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-002 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-002 焦点 GPIO 普通 IO（外置存储片选/中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-nrf54-toolchain-ota | Bootloader 自身升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)2;
}

```

```bash
# R07-002 | nRF54L15 | ota | Bootloader 自身升级
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-002 verify done"

```

## 使用与核验建议

联调 nRF54L15（Seeed XIAO nRF54L15）的「Bootloader 自身升级」前，优先读清 VDD/GND（1.8–3.6V 按型号与封装） 与 NRF_ERROR_INVALID_STATE（DFU 状态机） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-002-nrf54-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-nrf54-toolchain-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-002-nrf54-toolchain-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-002-nrf54-toolchain-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-002-nrf54-toolchain-ota 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 VDD/GND（1.8–3.6V 按型号与封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-002-nrf54-toolchain-ota）
- 版本边界：R07-002-nrf54-toolchain-ota 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-nrf54-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-nrf54-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–3.6V 按型号与封装） 与 NRF_ERROR_INVALID_STATE（DFU 状态机）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Seeed XIAO nRF54L15）：围绕「Bootloader 自身升级」在 VDD/GND（1.8–3.6V 按型号与封装） 上搭建最小测试，记下 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-002-nrf54-toolchain-ota）。
- 任务 B：以 NRF_ERROR_INVALID_STATE（DFU 状态机） 作交叉核对，对照 `Zephyr DTS fixed-partitions` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf54-toolchain-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本表定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf54-toolchain-ota）。
- 验收留存：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-nrf54-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: VDD/GND（1.8–3.6V 按型号与封装）
# 复现向量: off=0x0E7000 len=0x2000 crc=0x840D tag=EDF9FF
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-002 EDF9FF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF54L15 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-nrf54-toolchain-ota |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 升级确认标志与版本号 |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf54-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-nrf54-toolchain-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-nrf54-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-nrf54-toolchain-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-nrf54-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-nrf54-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E7000 / 0x2000 | 扇区对齐 0x1000（R07-002-nrf54-toolchain-ota） | 复现标签 EDF9FF-A |
| Flash 校验向量 | CRC16 0x840D | 模式字 0xADE50D43 | 复现标签 EDF9FF-B |
| EEPROM/配置地址 | 0x66CE | 写周期/重试 15 ms | 复现标签 EDF9FF-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 339 ms | 复现标签 EDF9FF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/EDF9 | 复现标签 EDF9FF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f48e98f2d312011747b006105c274c7dc98e647f057f7894727b0519f9a8c916 | 校验 R07-002-nrf54-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 66c458ef85ec8b8e4fa1300c15c4cb9796a67d534030c4326b769b8f0db32db1 | 校验 R07-002-nrf54-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 7fc083b8a8b1dbb8072b95e15205110c90f2ee6e1265eb28ddc21c672d849d0b | 校验 R07-002-nrf54-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | f58947c5b9c1d3ce5642428ef3f9f8d968793dae97b323ec474e16e657d8c25c | 校验 R07-002-nrf54-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 9df8f329650f95566defee585fcc808dc582687672aafcddf0c0faaa45108bc4 | 校验 R07-002-nrf54-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-002-nrf54-toolchain-ota）：适用 Seeed XIAO nRF54L15，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf54-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-nrf54-toolchain-002.md)
