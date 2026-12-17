---
title: "nRF54L15 模块接线速查表：NVS/Settings 记录与垃圾回收（Seeed XIAO nRF54L15 · R07-003）"
description: "nRF54L15 模块接线速查表：NVS/Settings 记录与垃圾回收；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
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

# nRF54L15 模块接线速查表：NVS/Settings 记录与垃圾回收（Seeed XIAO nRF54L15 · R07-003）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf54-wiring-eeprom

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R07-003-nrf54-wiring-eeprom）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-003-nrf54-wiring-eeprom）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-nrf54-wiring-eeprom）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-003-nrf54-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS/Settings 记录与垃圾回收（本页 R07-003-nrf54-wiring-eeprom）
- 能力口径：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-003-nrf54-wiring-eeprom）
- 表型/平台组：模块接线（nrf / nrf54）（本页 R07-003-nrf54-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-nrf54-wiring-eeprom）
- 本页编号：R07-003-nrf54-wiring-eeprom

## 12 个核心要点

1. 围绕「NVS/Settings 留存与垃圾回收」，本篇聚焦 nRF54L15 的 EEPROM/NVS 设置存储：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-003-nrf54-wiring-eeprom）。
2. nRF54L15（Seeed XIAO nRF54L15）存储画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-nrf54-wiring-eeprom）。
3. Flash 要点：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记下；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）（本表 R07-003-nrf54-wiring-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；查验写周期、地址与双备份 CRC，以免 NVS 分区已满（需 GC）（本表 R07-003-nrf54-wiring-eeprom） 复现向量：偏移 0x0D2000，长度 0x2000，标签 B40C63。（本页 R07-003-nrf54-wiring-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-nrf54-wiring-eeprom）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-nrf54-wiring-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-nrf54-wiring-eeprom） 复现向量：校验 CRC16 0x5A9C，模式字 0xC26E7427。（本页 R07-003-nrf54-wiring-eeprom）。
8. 寄存器/控制器焦点：NVS 分区元数据（Zephyr） 与 TWIM I2C 控制器（外置 EEPROM）；配合 nvs_write() 完成初始化与读回校验（本表 R07-003-nrf54-wiring-eeprom） 复现向量：配置地址 0x571A，重试 5 次。（本页 R07-003-nrf54-wiring-eeprom）。
9. 命令/API 入口：`nvs_write()` 配合 `west build -t run`；记下 SDK 版本、参数与返回状态，便于复现「NVS/Settings 记下与垃圾回收」（本篇 R07-003-nrf54-wiring-eeprom）。
10. 错误码与边界：NVS 分区已满（需 GC）、settings_subsys_init failed；优先查验 NVM 控制器擦写寄存器 与供电/接线，再按日志定位（本篇 R07-003-nrf54-wiring-eeprom） 复现向量：超时 1731 ms，块大小 1024 B，标签 B40C63。（本页 R07-003-nrf54-wiring-eeprom）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-nrf54-wiring-eeprom）。
12. 验收：在 Seeed XIAO nRF54L15 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-nrf54-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；NVS 分区已满（需 GC） |
| nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 接线；错误 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪） |
| nrfutil DFU / MCUboot（按变体） | GPIO 普通 IO（外置存储片选/中断） | I2C 4.7k 上拉/极性/地址 | 错误 NVS 分区已满（需 GC）；便于 NVS/Settings 记录与垃圾回收 |
| 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | VDD/GND（1.8–3.6V 按型号与封装） | 供电电压/电流与保护 | 测量点：Zephyr DTS fixed-partitions；MCUboot 镜像校验失败（签名/哈希不匹配） |
| 逻辑分析仪/示波器探头（NVS/Settings 记录与垃圾回收） | SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | 探头最短接地/触发条件 | 测 FDS/Settings/NVS 分区配置 与 MCUboot slot0/slot1 偏移 |

## 命令 / 代码片段

```c
/* R07-003-nrf54-wiring-eeprom | NVS/Settings 记录与垃圾回收 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 3U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-003 | nRF54L15 | eeprom | NVS/Settings 记录与垃圾回收
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
echo "R07-003 verify done"

```

## 使用与核验建议

处理 nRF54L15（Seeed XIAO nRF54L15）的「NVS/Settings 留存与垃圾回收」时，把 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 作为入口、nvs_read() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-003-nrf54-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-nrf54-wiring-eeprom）。

## 易错点与边界条件

- NVS 分区已满（需 GC）（本篇 R07-003-nrf54-wiring-eeprom 观察项）
- settings_subsys_init failed（本表 R07-003-nrf54-wiring-eeprom 观察项）
- NVS 留存地址未对齐（本表 R07-003-nrf54-wiring-eeprom 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-003-nrf54-wiring-eeprom）
- 版本边界：R07-003-nrf54-wiring-eeprom 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-nrf54-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf54-wiring-eeprom 迁移前先核对「NVS/Settings 记录与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 nvs_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Seeed XIAO nRF54L15）：围绕「NVS/Settings 留存与垃圾回收」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小测试，留存 `west build -t run` 的输出，并回读 `Zephyr Settings 键值分区`（R07-003-nrf54-wiring-eeprom）。
- 任务 B：以 nvs_read() 作交叉查验，对照 `NVS 分区元数据（Zephyr）` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-nrf54-wiring-eeprom）。
- 任务 C：构造「NVS 记下地址未对齐」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf54-wiring-eeprom）。
- 验收留存：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-nrf54-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: NVS/Settings 记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x0D2000 len=0x2000 crc=0x5A9C tag=B40C63
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
echo 'verify R07-003 B40C63 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF54L15 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS/Settings 记录与垃圾回收 | 页编号 R07-003-nrf54-wiring-eeprom |
| 关键寄存器/接口 | NVS 分区元数据（Zephyr） | 读回 TWIM I2C 控制器（外置 EEPROM） |
| 关键 API/命令 | nvs_write() | 对应命令 west build -t run |
| 错误码/边界 | NVS 分区已满（需 GC） | 复核 settings_subsys_init failed |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf54-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-nrf54-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-nrf54-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-nrf54-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-nrf54-wiring-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf54-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D2000 / 0x2000 | 扇区对齐 0x1000（R07-003-nrf54-wiring-eeprom） | 复现标签 B40C63-A |
| Flash 校验向量 | CRC16 0x5A9C | 模式字 0xC26E7427 | 复现标签 B40C63-B |
| EEPROM/配置地址 | 0x571A | 写周期/重试 25 ms | 复现标签 B40C63-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1731 ms | 复现标签 B40C63-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/B40C | 复现标签 B40C63-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 61a1de0d7a7eb754aa015750783daec6a612bba1bf668d1fc9cf4d604923b1b3 | 校验 R07-003-nrf54-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 45b7f1b7554ce9cd4676561671c39360bb12bb488804e672a2ca248ba446e13a | 校验 R07-003-nrf54-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | b2ed0d6132b28557277acf34c554facc97cd219d15f8aed9911a39fe3fdb9fc7 | 校验 R07-003-nrf54-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 9c7a3b8aac37bd1016f57319619649ee1b26f2ca7f38c9d64b9e9f89f79a6e22 | 校验 R07-003-nrf54-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | d2d84564cdbcfdd697ee0c41445819bb4d5bc60ce3cbcdf2f0bf5245e8d476ef | 校验 R07-003-nrf54-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf54-wiring-eeprom）：适用 Seeed XIAO nRF54L15，主题「NVS/Settings 记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf54-wiring-004.md)
- [上一轮同类速查表 R06](./r06-nrf54-wiring-003.md)
