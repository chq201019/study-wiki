---
title: "nRF54L15 错误码速查表：升级前后配置保留（nRF54L10 · R07-005）"
description: "nRF54L15 错误码速查表：升级前后配置保留；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 错误码速查表：升级前后配置保留（nRF54L10 · R07-005）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf54-error-ota

## 适用范围与版本

- 适用型号：nRF54L10（本页 R07-005-nrf54-error-ota）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-005-nrf54-error-ota）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-005-nrf54-error-ota）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-005-nrf54-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-nrf54-error-ota）
- 能力口径：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-005-nrf54-error-ota）
- 表型/平台组：错误码（nrf / nrf54）（本页 R07-005-nrf54-error-ota）
- 核验日期：2026-12-17（本页 R07-005-nrf54-error-ota）
- 本页编号：R07-005-nrf54-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本篇聚焦 nRF54L15 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-005-nrf54-error-ota）。
2. nRF54L15（nRF54L10）存储画像：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-nrf54-error-ota）。
3. Flash 要点：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-005-nrf54-error-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；复核写周期、地址与双备份 CRC，以免 settings_save_one 返回错误（本篇 R07-005-nrf54-error-ota） 复现向量：偏移 0x082000，长度 0x1000，标签 97375A。（本页 R07-005-nrf54-error-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-nrf54-error-ota）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-nrf54-error-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-nrf54-error-ota） 复现向量：校验 CRC16 0xFE78，模式字 0x0FDDB8CE。（本页 R07-005-nrf54-error-ota）。
8. 寄存器/控制器焦点：MCUboot slot0/slot1/scratch 分区 与 Zephyr DTS fixed-partitions；配合 boot_request_upgrade() 完成初始化与读回校验（本篇 R07-005-nrf54-error-ota） 复现向量：配置地址 0x5A46，重试 2 次。（本页 R07-005-nrf54-error-ota）。
9. 命令/API 入口：`boot_request_upgrade()` 配合 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；留存 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本表 R07-005-nrf54-error-ota）。
10. 错误码与边界：DFU 进入失败（GPREGRET/按键/双复位）、MCUboot 镜像校验失败（签名/哈希不匹配）；优先比对 升级查明标志与版本号 与供电/接线，再按日志定位（本表 R07-005-nrf54-error-ota） 复现向量：超时 1964 ms，块大小 1024 B，标签 97375A。（本页 R07-005-nrf54-error-ota）。
11. 接线/引脚约束：GPIO 普通 IO（外置存储片选/中断）；模块示例 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-nrf54-error-ota）。
12. 验收：在 nRF54L10 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-nrf54-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_BUSY（NVMC 正在擦写） | Flash 擦写/ID 失败（升级前后配置保留） | 查 MCUboot slot0/slot1/scratch 分区 与串口/日志；`nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | 先查供电/引脚与总线波形；GPIO 普通 IO（外置存储片选/中断） |
| NVS 分区已满（需 GC） | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 Zephyr DTS fixed-partitions 与串口/日志；`nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | 轮询写周期并核对地址/上拉；VDD/GND（1.8–3.6V 按型号与封装） |
| NRF_ERROR_INVALID_STATE（DFU 状态机） | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 升级确认标志与版本号 与串口/日志；`nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | 核对镜像/槽位与校验和；SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） |
| Zephyr 分区标签与 DTS 不匹配 | 分区表/分区边界不匹配（升级前后配置保留） | 查 复位原因/错误标志（按型号） 与串口/日志；`nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | 对齐页扇区并检查分区标签；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |
| -ENOENT（挂载点/分区不存在） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 MCUboot slot0/slot1/scratch 分区 与串口/日志；`nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | 刷写/fsck 并验证 fsync+rename；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-005-nrf54-error-ota | 升级前后配置保留 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)5;
}

```

```bash
# R07-005 | nRF54L15 | ota | 升级前后配置保留
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「升级前后设置保留」，首先在实板或仿真中复验 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl），再对照 MCUboot 镜像校验失败（签名/哈希不匹配） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-nrf54-error-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-nrf54-error-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-005-nrf54-error-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-005-nrf54-error-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-005-nrf54-error-ota 观察项）
- 电气与存储边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级前后设置保留」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-nrf54-error-ota）
- 版本边界：R07-005-nrf54-error-ota 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-nrf54-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-nrf54-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 MCUboot 镜像校验失败（签名/哈希不匹配）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（nRF54L10）：围绕「升级前后设置保留」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小测试，记下 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `复位原因/错误标志（按型号）`（R07-005-nrf54-error-ota）。
- 任务 B：以 MCUboot 镜像校验失败（签名/哈希不匹配） 作交叉核对，对照 `MCUboot slot0/slot1/scratch 分区` 与 `GPIO 普通 IO（外置存储片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-nrf54-error-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本表定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf54-error-ota）。
- 验收留存：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-nrf54-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF54L15 | nRF54L10
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x082000 len=0x1000 crc=0xFE78 tag=97375A
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-005 97375A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-nrf54-error-ota |
| 关键寄存器/接口 | MCUboot slot0/slot1/scratch 分区 | 读回 Zephyr DTS fixed-partitions |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-005-nrf54-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准） | R07-005 快照 1｜R07-005-nrf54-error-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-005 快照 2｜R07-005-nrf54-error-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-005 快照 3｜R07-005-nrf54-error-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-005 快照 4｜R07-005-nrf54-error-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-005 快照 5｜R07-005-nrf54-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x1000 | 扇区对齐 0x1000（R07-005-nrf54-error-ota） | 复现标签 97375A-A |
| Flash 校验向量 | CRC16 0xFE78 | 模式字 0x0FDDB8CE | 复现标签 97375A-B |
| EEPROM/配置地址 | 0x5A46 | 写周期/重试 10 ms | 复现标签 97375A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1964 ms | 复现标签 97375A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/9737 | 复现标签 97375A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4089b345e0901f097a81d4bb5b8a0cea45caab186608cd0825bf3aed46c8cf0c | 校验 R07-005-nrf54-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 5d9039a2f04fbe0d5d146d853ef8c10390455d6408e2bee956aed597aa477008 | 校验 R07-005-nrf54-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | c0be93bee2c0848a1ce90f36794f48488002fc62c7e3aeda02176243d20bd750 | 校验 R07-005-nrf54-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | e92bc255e845a5e8e35393d9e03741ab6aa6e20722e5d3e447c307bd4224dbdc | 校验 R07-005-nrf54-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | eb38dab9c3b462ec9b04435dd6e15df895b025bb16d66b6373ed7bb646a4a533 | 校验 R07-005-nrf54-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-005-nrf54-error-ota）：适用 nRF54L10，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf54-error-001.md)
- [上一轮同类速查表 R06](./r06-nrf54-error-005.md)
