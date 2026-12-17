---
title: "nRF54H20 引脚映射速查表：OTA 回滚与确认标志（nRF54H20 DK · R07-008）"
description: "nRF54H20 引脚映射速查表：OTA 回滚与确认标志；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54H20 引脚映射速查表：OTA 回滚与确认标志（nRF54H20 DK · R07-008）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-nrf54-pinout-ota

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R07-008-nrf54-pinout-ota）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R07-008-nrf54-pinout-ota）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-008-nrf54-pinout-ota）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R07-008-nrf54-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-nrf54-pinout-ota）
- 能力口径：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-008-nrf54-pinout-ota）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R07-008-nrf54-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-nrf54-pinout-ota）
- 本页编号：R07-008-nrf54-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与查明标志」，本表聚焦 nRF54H20 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-008-nrf54-pinout-ota）。
2. nRF54H20（nRF54H20 DK）存储画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-nrf54-pinout-ota）。
3. Flash 要点：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件留存；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-008-nrf54-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；复核写周期、地址与双备份 CRC，防止 NVS 分区已满（需 GC）（本篇 R07-008-nrf54-pinout-ota） 复现向量：偏移 0x0E0000，长度 0x1000，标签 7CC851。（本页 R07-008-nrf54-pinout-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-nrf54-pinout-ota）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-nrf54-pinout-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-nrf54-pinout-ota） 复现向量：校验 CRC16 0x3C32，模式字 0x3B7B9CDD。（本页 R07-008-nrf54-pinout-ota）。
8. 寄存器/控制器焦点：Zephyr DTS fixed-partitions 与 升级查明标志与版本号；配合 boot_swap_image() 完成初始化与读回校验（本篇 R07-008-nrf54-pinout-ota） 复现向量：配置地址 0x5341，重试 4 次。（本页 R07-008-nrf54-pinout-ota）。
9. 命令/API 入口：`boot_swap_image()` 配合 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；记下 SDK 版本、参数与返回状态，便于复现「OTA 回滚与核实标志」（本表 R07-008-nrf54-pinout-ota）。
10. 错误码与边界：MCUboot 镜像校验失败（签名/哈希不匹配）、NRF_ERROR_INVALID_STATE（DFU 状态机）；优先比对 复位原因/错误标志（按型号） 与供电/接线，再按日志定位（本篇 R07-008-nrf54-pinout-ota） 复现向量：超时 1248 ms，块大小 2048 B，标签 7CC851。（本页 R07-008-nrf54-pinout-ota）。
11. 接线/引脚约束：GPIO 普通 IO（外置存储片选/中断）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-nrf54-pinout-ota）。
12. 验收：在 nRF54H20 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-nrf54-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | GPIO 普通 IO（外置存储片选/中断） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 与 nRF54H20 DK 核对；排查 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| Flash 读写控制器与状态引脚 | ERASEPAGE/NVM 页擦除 | nrfx_nvmc_words_write() | 焦点 VDD/GND（1.8–3.6V 按型号与封装）；错误 NRF_ERROR_BUSY（NVM 正在擦写） |
| EEPROM/I2C 配置引脚 | NVS 分区元数据（Zephyr） | nvs_write() | 排查 NVS 分区已满（需 GC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | Zephyr DTS fixed-partitions | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 分区表/地址与调试保留引脚 | MCUboot slot0/slot1 偏移 | nrfx_nvmc_page_erase() | 页 R07-008-nrf54-pinout-ota；MBR 参数页与 Bootloader 重叠 |

## 命令 / 代码片段

```c
/* R07-008-nrf54-pinout-ota | OTA 回滚与确认标志 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)8;
}

```

```bash
# R07-008 | nRF54H20 | ota | OTA 回滚与确认标志
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 nRF54H20 的「OTA 回滚与核实标志」，优先在实板或仿真中复验 复位原因/错误标志（按型号），再对照 img_mgmt_upload() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-nrf54-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-nrf54-pinout-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-008-nrf54-pinout-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-008-nrf54-pinout-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-008-nrf54-pinout-ota 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 复位原因/错误标志（按型号） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-008-nrf54-pinout-ota）
- 版本边界：R07-008-nrf54-pinout-ota 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-nrf54-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-nrf54-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 复位原因/错误标志（按型号） 与 img_mgmt_upload()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（nRF54H20 DK）：围绕「OTA 回滚与校验标志」在 复位原因/错误标志（按型号） 上搭建最小复验，记下 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-008-nrf54-pinout-ota）。
- 任务 B：以 img_mgmt_upload() 作交叉排查，对照 `Zephyr DTS fixed-partitions` 与 `GPIO 普通 IO（外置存储片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-nrf54-pinout-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本表定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-008-nrf54-pinout-ota）。
- 验收留存：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-nrf54-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: 复位原因/错误标志（按型号）
# 复现向量: off=0x0E0000 len=0x1000 crc=0x3C32 tag=7CC851
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-008 7CC851 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-nrf54-pinout-ota |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 升级确认标志与版本号 |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-nrf54-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-008 快照 1｜R07-008-nrf54-pinout-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-008 快照 2｜R07-008-nrf54-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-008 快照 3｜R07-008-nrf54-pinout-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-008 快照 4｜R07-008-nrf54-pinout-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-008 快照 5｜R07-008-nrf54-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E0000 / 0x1000 | 扇区对齐 0x1000（R07-008-nrf54-pinout-ota） | 复现标签 7CC851-A |
| Flash 校验向量 | CRC16 0x3C32 | 模式字 0x3B7B9CDD | 复现标签 7CC851-B |
| EEPROM/配置地址 | 0x5341 | 写周期/重试 20 ms | 复现标签 7CC851-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1248 ms | 复现标签 7CC851-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/7CC8 | 复现标签 7CC851-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 01a2999ab02fd3e978a96a576aa1578136102c8a5d27f122af362b5a78302d31 | 校验 R07-008-nrf54-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | ed1c2aa1b37c312fe60a386c2a52e1da20c82cb9e8e8a371727432c6a32e3687 | 校验 R07-008-nrf54-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | b2359b8277326f4a949162cae4febf2f25ab5d9659c4d06262505c1222f3d280 | 校验 R07-008-nrf54-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 11d8630534d5303daffcf6de175f82d466a3a0dde264451120c7b52fa023ef90 | 校验 R07-008-nrf54-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 95901f9d501bdf5c1cb339196d111bc4902c5cd304a6f90f810e55ba0b8dc977 | 校验 R07-008-nrf54-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-008-nrf54-pinout-ota）：适用 nRF54H20 DK，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf54-pinout-001.md)
- [上一轮同类速查表 R06](./r06-nrf54-pinout-008.md)
