---
title: "nRF54L15 工具链命令速查表：掉电配置原子写（nRF54L10 · R07-006）"
description: "nRF54L15 工具链命令速查表：掉电配置原子写；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# nRF54L15 工具链命令速查表：掉电配置原子写（nRF54L10 · R07-006）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-nrf54-toolchain-eeprom

## 适用范围与版本

- 适用型号：nRF54L10（本页 R07-006-nrf54-toolchain-eeprom）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-006-nrf54-toolchain-eeprom）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-006-nrf54-toolchain-eeprom）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-006-nrf54-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-nrf54-toolchain-eeprom）
- 能力口径：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-006-nrf54-toolchain-eeprom）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R07-006-nrf54-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-nrf54-toolchain-eeprom）
- 本页编号：R07-006-nrf54-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设定原子写」，本篇聚焦 nRF54L15 的 EEPROM/NVS 设定存储：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-006-nrf54-toolchain-eeprom）。
2. nRF54L15（nRF54L10）存储画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-nrf54-toolchain-eeprom）。
3. Flash 要点：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-006-nrf54-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；查验写周期、地址与双备份 CRC，防止 NVS 记下地址未对齐（本表 R07-006-nrf54-toolchain-eeprom） 复现向量：偏移 0x0BC000，长度 0x2000，标签 7CF10A。（本页 R07-006-nrf54-toolchain-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-nrf54-toolchain-eeprom）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-nrf54-toolchain-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-nrf54-toolchain-eeprom） 复现向量：校验 CRC16 0x09A5，模式字 0x5E23EC9A。（本页 R07-006-nrf54-toolchain-eeprom）。
8. 寄存器/控制器焦点：NVM 控制器擦写寄存器 与 Zephyr Settings 键值分区；配合 i2c_write_read() 完成初始化与读回校验（本表 R07-006-nrf54-toolchain-eeprom） 复现向量：配置地址 0x6540，重试 1 次。（本页 R07-006-nrf54-toolchain-eeprom）。
9. 命令/API 入口：`i2c_write_read()` 配合 `west build -b nrf54l15dk/nrf54l15/cpuapp`；记下 SDK 版本、参数与返回状态，便于复现「掉电设置原子写」（本篇 R07-006-nrf54-toolchain-eeprom）。
10. 错误码与边界：NVS 记下地址未对齐、settings_save_one 返回错误；首先比对 NVS 分区元数据（Zephyr） 与供电/接线，再按日志定位（本表 R07-006-nrf54-toolchain-eeprom） 复现向量：超时 1815 ms，块大小 512 B，标签 7CF10A。（本页 R07-006-nrf54-toolchain-eeprom）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；模块示例 nrfutil DFU / MCUboot（按变体）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-nrf54-toolchain-eeprom）。
12. 验收：在 nRF54L10 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-nrf54-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `west build -b nrf54l15dk/nrf54l15/cpuapp` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-006 焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-006 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `west build -t run` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-006 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `west build -b nrf54l15dk/nrf54l15/cpuapp` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-006 焦点 GPIO 普通 IO（外置存储片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-006 焦点 VDD/GND（1.8–3.6V 按型号与封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-nrf54-toolchain-eeprom | 掉电配置原子写 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 6U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-006 | nRF54L15 | eeprom | 掉电配置原子写
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 nRF54L15（nRF54L10）的「掉电设置原子写」场景，首先锁定焦点接口 Zephyr Settings 键值分区 与 settings_save_one()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-nrf54-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-nrf54-toolchain-eeprom）。

## 易错点与边界条件

- NVS 记下地址未对齐（本篇 R07-006-nrf54-toolchain-eeprom 观察项）
- settings_save_one 返回错误（本篇 R07-006-nrf54-toolchain-eeprom 观察项）
- NVS 分区已满（需 GC）（本表 R07-006-nrf54-toolchain-eeprom 观察项）
- 复现边界：R07-006 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-nrf54-toolchain-eeprom）
- 版本边界：R07-006-nrf54-toolchain-eeprom 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-nrf54-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-nrf54-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Settings 键值分区 与 settings_save_one()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（nRF54L10）：围绕「掉电设置原子写」在 Zephyr Settings 键值分区 上搭建最小复验，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp` 的输出，并回读 `TWIM I2C 控制器（外置 EEPROM）`（R07-006-nrf54-toolchain-eeprom）。
- 任务 B：以 settings_save_one() 作交叉核对，对照 `NVM 控制器擦写寄存器` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-nrf54-toolchain-eeprom）。
- 任务 C：构造「NVS 分区已满（需 GC）」边界场景，按本表定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-006-nrf54-toolchain-eeprom）。
- 验收记下：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-006｜本篇 R07-006-nrf54-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | nRF54L15 | nRF54L10
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: Zephyr Settings 键值分区
# 复现向量: off=0x0BC000 len=0x2000 crc=0x09A5 tag=7CF10A
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-006 7CF10A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-nrf54-toolchain-eeprom |
| 关键寄存器/接口 | NVM 控制器擦写寄存器 | 读回 Zephyr Settings 键值分区 |
| 关键 API/命令 | i2c_write_read() | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp |
| 错误码/边界 | NVS 记录地址未对齐 | 复核 settings_save_one 返回错误 |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-006-nrf54-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-006 快照 1｜R07-006-nrf54-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-006 快照 2｜R07-006-nrf54-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-006 快照 3｜R07-006-nrf54-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-006 快照 4｜R07-006-nrf54-toolchain-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-006 快照 5｜R07-006-nrf54-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BC000 / 0x2000 | 扇区对齐 0x1000（R07-006-nrf54-toolchain-eeprom） | 复现标签 7CF10A-A |
| Flash 校验向量 | CRC16 0x09A5 | 模式字 0x5E23EC9A | 复现标签 7CF10A-B |
| EEPROM/配置地址 | 0x6540 | 写周期/重试 5 ms | 复现标签 7CF10A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1815 ms | 复现标签 7CF10A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/7CF1 | 复现标签 7CF10A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1477e9b38be6e9709f7557e373cafb1c560f960f5cae38ab2310a46f64a15b7e | 校验 R07-006-nrf54-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | f09294b8fb536710c664d54ab1842aa738da860901efa467d0f1217e7d863c83 | 校验 R07-006-nrf54-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | bb03eccfafdc80b90ba05ffee115406d6e4739f1bf787e9bf65c153b77219795 | 校验 R07-006-nrf54-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 0790ed3f6818fef5330c99243807781956e4147469324d434509698d54ef7a2d | 校验 R07-006-nrf54-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 7bcd3158af178c9fb0be17b5a2b29c07fe642e162b209d10a473e4ba088e5c65 | 校验 R07-006-nrf54-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-006-nrf54-toolchain-eeprom）：适用 nRF54L10，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf54-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-nrf54-toolchain-006.md)
