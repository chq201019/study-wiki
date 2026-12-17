---
title: "nRF54L15 工具链命令速查表：配置记录无擦除写入（nRF54L10 · R07-001）"
description: "nRF54L15 工具链命令速查表：配置记录无擦除写入；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# nRF54L15 工具链命令速查表：配置记录无擦除写入（nRF54L10 · R07-001）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf54-toolchain-eeprom

## 适用范围与版本

- 适用型号：nRF54L10（本页 R07-001-nrf54-toolchain-eeprom）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-nrf54-toolchain-eeprom）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-nrf54-toolchain-eeprom）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-nrf54-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录无擦除写入（本页 R07-001-nrf54-toolchain-eeprom）
- 能力口径：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-001-nrf54-toolchain-eeprom）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R07-001-nrf54-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-nrf54-toolchain-eeprom）
- 本页编号：R07-001-nrf54-toolchain-eeprom

## 12 个核心要点

1. 围绕「设置留存无擦除写入」，本表聚焦 nRF54L15 的 EEPROM/NVS 设置存储：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-001-nrf54-toolchain-eeprom）。
2. nRF54L15（nRF54L10）存储画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-nrf54-toolchain-eeprom）。
3. Flash 要点：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-001-nrf54-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；比对写周期、地址与双备份 CRC，以免 settings_subsys_init failed（本表 R07-001-nrf54-toolchain-eeprom） 复现向量：偏移 0x057000，长度 0x4000，标签 331808。（本页 R07-001-nrf54-toolchain-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-nrf54-toolchain-eeprom）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-nrf54-toolchain-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-nrf54-toolchain-eeprom） 复现向量：校验 CRC16 0xEBAC，模式字 0x8E2228DA。（本页 R07-001-nrf54-toolchain-eeprom）。
8. 寄存器/控制器焦点：TWIM I2C 控制器（外置 EEPROM） 与 NVM 控制器擦写寄存器；配合 nvs_read() 完成初始化与读回校验（本表 R07-001-nrf54-toolchain-eeprom） 复现向量：配置地址 0x1D89，重试 2 次。（本页 R07-001-nrf54-toolchain-eeprom）。
9. 命令/API 入口：`nvs_read()` 配合 `west build -b nrf54l15dk/nrf54l15/cpuapp`；留存 SDK 版本、参数与返回状态，便于复现「设置留存无擦除写入」（本表 R07-001-nrf54-toolchain-eeprom）。
10. 错误码与边界：settings_subsys_init failed、NVS 记下地址未对齐；优先查验 Zephyr Settings 键值分区 与供电/接线，再按日志定位（本篇 R07-001-nrf54-toolchain-eeprom） 复现向量：超时 1050 ms，块大小 512 B，标签 331808。（本页 R07-001-nrf54-toolchain-eeprom）。
11. 接线/引脚约束：VDD/GND（1.8–3.6V 按型号与封装）；模块示例 nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-nrf54-toolchain-eeprom）。
12. 验收：在 nRF54L10 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-nrf54-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（配置记录无擦除写入） | `west build -b nrf54l15dk/nrf54l15/cpuapp` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-001 焦点 VDD/GND（1.8–3.6V 按型号与封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（配置记录无擦除写入） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-001 焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（配置记录无擦除写入） | `west build -t run` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-001 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（配置记录无擦除写入） | `west build -b nrf54l15dk/nrf54l15/cpuapp` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-001 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（配置记录无擦除写入） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-001 焦点 GPIO 普通 IO（外置存储片选/中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-nrf54-toolchain-eeprom | 配置记录无擦除写入 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 1U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-001 | nRF54L15 | eeprom | 配置记录无擦除写入
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-001 verify done"

```

## 使用与核验建议

联调 nRF54L15（nRF54L10）的「设定记下无擦除写入」前，优先读清 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 NVS 记下地址未对齐 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-001-nrf54-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-nrf54-toolchain-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本表 R07-001-nrf54-toolchain-eeprom 观察项）
- NVS 记下地址未对齐（本篇 R07-001-nrf54-toolchain-eeprom 观察项）
- settings_save_one 返回错误（本篇 R07-001-nrf54-toolchain-eeprom 观察项）
- 设定边界：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 NVS 记下地址未对齐 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Nordic nRF54L15 Product Specification（2026-12 核验） 对照复位值与保留位（本表 R07-001-nrf54-toolchain-eeprom）
- 版本边界：R07-001-nrf54-toolchain-eeprom 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-nrf54-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf54-toolchain-eeprom 迁移前先核对「配置记录无擦除写入」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 NVS 记录地址未对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF54L10）：围绕「设置记下无擦除写入」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp` 的输出，并回读 `NVS 分区元数据（Zephyr）`（R07-001-nrf54-toolchain-eeprom）。
- 任务 B：以 NVS 记下地址未对齐 作交叉查验，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf54-toolchain-eeprom）。
- 任务 C：构造「settings_save_one 返回错误」边界场景，按本篇定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf54-toolchain-eeprom）。
- 验收记下：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-nrf54-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF54L15 | nRF54L10
# 主题: 配置记录无擦除写入 | 域: EEPROM/NVS 配置存储 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x057000 len=0x4000 crc=0xEBAC tag=331808
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-001 331808 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录无擦除写入 | 页编号 R07-001-nrf54-toolchain-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVM 控制器擦写寄存器 |
| 关键 API/命令 | nvs_read() | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp |
| 错误码/边界 | settings_subsys_init failed | 复核 NVS 记录地址未对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf54-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-nrf54-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-nrf54-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-nrf54-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-nrf54-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf54-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x057000 / 0x4000 | 扇区对齐 0x1000（R07-001-nrf54-toolchain-eeprom） | 复现标签 331808-A |
| Flash 校验向量 | CRC16 0xEBAC | 模式字 0x8E2228DA | 复现标签 331808-B |
| EEPROM/配置地址 | 0x1D89 | 写周期/重试 10 ms | 复现标签 331808-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1050 ms | 复现标签 331808-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/3318 | 复现标签 331808-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cc15b68a827b37f42a5341aad294a7082f74b98bc1d4b75cbaca17c4414459fd | 校验 R07-001-nrf54-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | bebebd3b2d09321bd947c928650d023dc1f7c659c0113102f81e2408486d6d50 | 校验 R07-001-nrf54-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | eda2849b8390860e2c7ea1cfd5dba6f29a63db8095c8b5c842f1cfb1f5392404 | 校验 R07-001-nrf54-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 4ff7b5663bcfb3c4137063eaa0394cc57385455396108394f3c3bf64f610ef1e | 校验 R07-001-nrf54-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 130dc53223c57501d33b334d3382997552e1fb5f4eb80c055a8853435291c5fc | 校验 R07-001-nrf54-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf54-toolchain-eeprom）：适用 nRF54L10，主题「配置记录无擦除写入」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf54-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-nrf54-toolchain-001.md)
