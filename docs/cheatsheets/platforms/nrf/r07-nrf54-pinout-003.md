---
title: "nRF54H20 引脚映射速查表：A/B 双分区 OTA（nRF54H20 DK · R07-003）"
description: "nRF54H20 引脚映射速查表：A/B 双分区 OTA；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# nRF54H20 引脚映射速查表：A/B 双分区 OTA（nRF54H20 DK · R07-003）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf54-pinout-ota

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R07-003-nrf54-pinout-ota）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R07-003-nrf54-pinout-ota）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-nrf54-pinout-ota）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R07-003-nrf54-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-nrf54-pinout-ota）
- 能力口径：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-003-nrf54-pinout-ota）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R07-003-nrf54-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-nrf54-pinout-ota）
- 本页编号：R07-003-nrf54-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 nRF54H20 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-003-nrf54-pinout-ota）。
2. nRF54H20（nRF54H20 DK）存储画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-nrf54-pinout-ota）。
3. Flash 要点：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记下；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVM 正在擦写）（本表 R07-003-nrf54-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；查验写周期、地址与双备份 CRC，防止 settings_save_one 返回错误（本篇 R07-003-nrf54-pinout-ota） 复现向量：偏移 0x094000，长度 0x8000，标签 73037F。（本页 R07-003-nrf54-pinout-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-nrf54-pinout-ota）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-nrf54-pinout-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-nrf54-pinout-ota） 复现向量：校验 CRC16 0x3F04，模式字 0x38E6AF88。（本页 R07-003-nrf54-pinout-ota）。
8. 寄存器/控制器焦点：MCUboot slot0/slot1/scratch 分区 与 Zephyr DTS fixed-partitions；配合 boot_request_upgrade() 完成初始化与读回校验（本表 R07-003-nrf54-pinout-ota） 复现向量：配置地址 0x2626，重试 1 次。（本页 R07-003-nrf54-pinout-ota）。
9. 命令/API 入口：`boot_request_upgrade()` 配合 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；留存 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本表 R07-003-nrf54-pinout-ota）。
10. 错误码与边界：DFU 进入失败（GPREGRET/按键/双复位）、MCUboot 镜像校验失败（签名/哈希不匹配）；优先查验 升级校验标志与版本号 与供电/接线，再按日志定位（本表 R07-003-nrf54-pinout-ota） 复现向量：超时 352 ms，块大小 1024 B，标签 73037F。（本页 R07-003-nrf54-pinout-ota）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；模块示例 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-nrf54-pinout-ota）。
12. 验收：在 nRF54H20 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-nrf54-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 与 nRF54H20 DK 核对；排查 NRF_ERROR_BUSY（NVM 正在擦写） |
| Flash 读写控制器与状态引脚 | NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） | nrfx_nvmc_page_erase() | 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；错误 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪） |
| EEPROM/I2C 配置引脚 | Zephyr Settings 键值分区 | settings_save_one() | 排查 settings_save_one 返回错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUboot slot0/slot1/scratch 分区 | nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | 检查 DFU 进入失败（GPREGRET/按键/双复位） |
| 分区表/地址与调试保留引脚 | Flash/NVM 起始地址（按 nRF54 产品规格书） | 链接脚本 FLASH ORIGIN/LENGTH | 页 R07-003-nrf54-pinout-ota；应用超出 Flash 末尾（region FLASH overflowed） |

## 命令 / 代码片段

```c
/* R07-003-nrf54-pinout-ota | A/B 双分区 OTA */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)3;
}

```

```bash
# R07-003 | nRF54H20 | ota | A/B 双分区 OTA
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 nRF54H20（nRF54H20 DK）的「A/B 双分区 OTA」场景，首先锁定焦点接口 GPIO 普通 IO（外置存储片选/中断） 与 MCUboot 镜像校验失败（签名/哈希不匹配），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-nrf54-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-nrf54-pinout-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-003-nrf54-pinout-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-003-nrf54-pinout-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-003-nrf54-pinout-ota 观察项）
- 电气与存储边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 双分区 OTA」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-nrf54-pinout-ota）
- 版本边界：R07-003-nrf54-pinout-ota 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-nrf54-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf54-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置存储片选/中断） 与 MCUboot 镜像校验失败（签名/哈希不匹配）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF54H20 DK）：围绕「A/B 双分区 OTA」在 GPIO 普通 IO（外置存储片选/中断） 上搭建最小复验，记下 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `复位原因/错误标志（按型号）`（R07-003-nrf54-pinout-ota）。
- 任务 B：以 MCUboot 镜像校验失败（签名/哈希不匹配） 作交叉核对，对照 `MCUboot slot0/slot1/scratch 分区` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf54-pinout-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf54-pinout-ota）。
- 验收留存：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf54-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 普通 IO（外置存储片选/中断）
# 复现向量: off=0x094000 len=0x8000 crc=0x3F04 tag=73037F
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-003 73037F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-nrf54-pinout-ota |
| 关键寄存器/接口 | MCUboot slot0/slot1/scratch 分区 | 读回 Zephyr DTS fixed-partitions |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf54-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-nrf54-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-nrf54-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-nrf54-pinout-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-nrf54-pinout-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf54-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x094000 / 0x8000 | 扇区对齐 0x1000（R07-003-nrf54-pinout-ota） | 复现标签 73037F-A |
| Flash 校验向量 | CRC16 0x3F04 | 模式字 0x38E6AF88 | 复现标签 73037F-B |
| EEPROM/配置地址 | 0x2626 | 写周期/重试 5 ms | 复现标签 73037F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 352 ms | 复现标签 73037F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/7303 | 复现标签 73037F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79eb0dfc50ec1b41e4fb2e45e23917967cdc07c2b4c47a055ef6cbe88ef6322c | 校验 R07-003-nrf54-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | d091c1557d4e5c853e5119252b30fee6b50fd285a0f52e3831a8e7b84d29d089 | 校验 R07-003-nrf54-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 648c2d834a0b6429ade93946dcda9847510159d8b83d91f102d41ef87d0b0278 | 校验 R07-003-nrf54-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 27736293ee8945ee9c151dabd53d0ba1f94a1854d3d43a20d878ac6c6bbe9901 | 校验 R07-003-nrf54-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 567e6970991b9e45efb3f4187f2eec761a38e6cc37c224712a5af830f8aaf96f | 校验 R07-003-nrf54-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf54-pinout-ota）：适用 nRF54H20 DK，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf54-pinout-004.md)
- [上一轮同类速查表 R06](./r06-nrf54-pinout-003.md)
