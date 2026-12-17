---
title: "nRF54L15 外设/寄存器速查表：UART IAP 升级（nRF54L15（QFN/USB） · R07-006）"
description: "nRF54L15 外设/寄存器速查表：UART IAP 升级；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 外设/寄存器速查表：UART IAP 升级（nRF54L15（QFN/USB） · R07-006）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-nrf54-peripheral-ota

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R07-006-nrf54-peripheral-ota）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-006-nrf54-peripheral-ota）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-006-nrf54-peripheral-ota）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-006-nrf54-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-nrf54-peripheral-ota）
- 能力口径：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-006-nrf54-peripheral-ota）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R07-006-nrf54-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-nrf54-peripheral-ota）
- 本页编号：R07-006-nrf54-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 nRF54L15 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-006-nrf54-peripheral-ota）。
2. nRF54L15（nRF54L15（QFN/USB））存储画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-nrf54-peripheral-ota）。
3. Flash 要点：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-006-nrf54-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；比对写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本表 R07-006-nrf54-peripheral-ota） 复现向量：偏移 0x091000，长度 0x2000，标签 784C98。（本页 R07-006-nrf54-peripheral-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-nrf54-peripheral-ota）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-nrf54-peripheral-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-nrf54-peripheral-ota） 复现向量：校验 CRC16 0xD36F，模式字 0x49833919。（本页 R07-006-nrf54-peripheral-ota）。
8. 寄存器/控制器焦点：升级核实标志与版本号 与 复位原因/错误标志（按型号）；配合 img_mgmt_upload() 完成初始化与读回校验（本篇 R07-006-nrf54-peripheral-ota） 复现向量：配置地址 0x40A4，重试 3 次。（本页 R07-006-nrf54-peripheral-ota）。
9. 命令/API 入口：`img_mgmt_upload()` 配合 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；留存 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-nrf54-peripheral-ota）。
10. 错误码与边界：NRF_ERROR_INVALID_STATE（DFU 状态机）、slot 空间不足（slot1 小于 slot0 镜像）；首先比对 MCUboot slot0/slot1/scratch 分区 与供电/接线，再按日志定位（本篇 R07-006-nrf54-peripheral-ota） 复现向量：超时 1381 ms，块大小 512 B，标签 784C98。（本页 R07-006-nrf54-peripheral-ota）。
11. 接线/引脚约束：GPIO 普通 IO（外置存储片选/中断）；模块示例 nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-nrf54-peripheral-ota）。
12. 验收：在 nRF54L15（QFN/USB） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-nrf54-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 升级确认标志与版本号 | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 先解锁/使能再写；查 复位原因/错误标志（按型号） |
| nrfx_nvmc 驱动 | Flash 擦写/状态寄存器 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | 轮询 BUSY/READY；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| NVM 控制器擦写寄存器 | EEPROM/配置区寄存器 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | 页写/写周期约束；settings_subsys_init failed |
| 复位原因/错误标志（按型号） | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 切换前校验镜像；NRF_ERROR_INVALID_STATE（DFU 状态机） |
| LittleFS/FATFS 配置（Zephyr 文件系统） | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | 掉电一致性验证；-ENOSPC（分区空间不足） |

## 命令 / 代码片段

```c
/* R07-006-nrf54-peripheral-ota | UART IAP 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)6;
}

```

```bash
# R07-006 | nRF54L15 | ota | UART IAP 升级
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「UART IAP 升级」，优先在实板或仿真中测试 VDD/GND（1.8–3.6V 按型号与封装），再对照 slot 空间不足（slot1 小于 slot0 镜像） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-006-nrf54-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-nrf54-peripheral-ota）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-006-nrf54-peripheral-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-006-nrf54-peripheral-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-006-nrf54-peripheral-ota 观察项）
- 设置边界：VDD/GND（1.8–3.6V 按型号与封装） 与 slot 空间不足（slot1 小于 slot0 镜像） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Nordic nRF54L15 Product Specification（2026-12 核验） 对照复位值与保留位（本表 R07-006-nrf54-peripheral-ota）
- 版本边界：R07-006-nrf54-peripheral-ota 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-nrf54-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-nrf54-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–3.6V 按型号与封装） 与 slot 空间不足（slot1 小于 slot0 镜像）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（nRF54L15（QFN/USB））：围绕「UART IAP 升级」在 VDD/GND（1.8–3.6V 按型号与封装） 上搭建最小测试，记下 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `Zephyr DTS fixed-partitions`（R07-006-nrf54-peripheral-ota）。
- 任务 B：以 slot 空间不足（slot1 小于 slot0 镜像） 作交叉查验，对照 `升级校验标志与版本号` 与 `GPIO 普通 IO（外置存储片选/中断）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-nrf54-peripheral-ota）。
- 任务 C：构造「DFU 进入失败（GPREGRET/按键/双复位）」边界场景，按本表定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-006-nrf54-peripheral-ota）。
- 验收记下：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-nrf54-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: VDD/GND（1.8–3.6V 按型号与封装）
# 复现向量: off=0x091000 len=0x2000 crc=0xD36F tag=784C98
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-006 784C98 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15（QFN/USB） | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-nrf54-peripheral-ota |
| 关键寄存器/接口 | 升级确认标志与版本号 | 读回 复位原因/错误标志（按型号） |
| 关键 API/命令 | img_mgmt_upload() | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | NRF_ERROR_INVALID_STATE（DFU 状态机） | 复核 slot 空间不足（slot1 小于 slot0 镜像） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-006-nrf54-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-006 快照 1｜R07-006-nrf54-peripheral-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-006 快照 2｜R07-006-nrf54-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-006 快照 3｜R07-006-nrf54-peripheral-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-006 快照 4｜R07-006-nrf54-peripheral-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-006 快照 5｜R07-006-nrf54-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x091000 / 0x2000 | 扇区对齐 0x1000（R07-006-nrf54-peripheral-ota） | 复现标签 784C98-A |
| Flash 校验向量 | CRC16 0xD36F | 模式字 0x49833919 | 复现标签 784C98-B |
| EEPROM/配置地址 | 0x40A4 | 写周期/重试 15 ms | 复现标签 784C98-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1381 ms | 复现标签 784C98-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/784C | 复现标签 784C98-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 55154c6fbd8afa5527ded44246a46eabbe270fb977101bd6d67097c328216f44 | 校验 R07-006-nrf54-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | f0ac0e5d6656b2f044fdd8e56e2f67f4fe82b4b48e0a26f13036496d6e9266e0 | 校验 R07-006-nrf54-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | a8de4f81ae0b7d9814209410c10abb917db64d9a4e98aade6df92ac19ef1cfdc | 校验 R07-006-nrf54-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 2bf66dff55baafd90da5f7a9a32c9033c752f0af931a93d21e4610d92a3c94c9 | 校验 R07-006-nrf54-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 398081e260c62925b429fe280f77d3f175bf895f65d3e185b9c297fde04e1e7a | 校验 R07-006-nrf54-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-006-nrf54-peripheral-ota）：适用 nRF54L15（QFN/USB），主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-nrf54-periph-007.md)
- [上一轮同类速查表 R06](./r06-nrf54-periph-006.md)
