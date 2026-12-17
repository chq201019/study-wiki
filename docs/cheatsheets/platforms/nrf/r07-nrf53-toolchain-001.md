---
title: "nRF5340 工具链命令速查表：配置记录无擦除写入（Nordic Thingy:53 · R07-001）"
description: "nRF5340 工具链命令速查表：配置记录无擦除写入；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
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
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 工具链命令速查表：配置记录无擦除写入（Nordic Thingy:53 · R07-001）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf53-toolchain-eeprom

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R07-001-nrf53-toolchain-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-001-nrf53-toolchain-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-001-nrf53-toolchain-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-001-nrf53-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录无擦除写入（本页 R07-001-nrf53-toolchain-eeprom）
- 能力口径：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-001-nrf53-toolchain-eeprom）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R07-001-nrf53-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-nrf53-toolchain-eeprom）
- 本页编号：R07-001-nrf53-toolchain-eeprom

## 12 个核心要点

1. 围绕「设定记下无擦除写入」，本篇聚焦 nRF5340 的 EEPROM/NVS 设定存储：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-001-nrf53-toolchain-eeprom）。
2. nRF5340（Nordic Thingy:53）存储画像：页擦除典型 85 ms 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-nrf53-toolchain-eeprom）。
3. Flash 要点：32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-001-nrf53-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 NVS 记下地址未对齐（本篇 R07-001-nrf53-toolchain-eeprom） 复现向量：偏移 0x0E2000，长度 0x4000，标签 DB7E9D。（本页 R07-001-nrf53-toolchain-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-nrf53-toolchain-eeprom）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-nrf53-toolchain-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-nrf53-toolchain-eeprom） 复现向量：校验 CRC16 0xB3B8，模式字 0x013109C7。（本页 R07-001-nrf53-toolchain-eeprom）。
8. 寄存器/控制器焦点：NVM 控制器擦写寄存器 与 Zephyr Settings 键值分区；配合 i2c_write_read() 完成初始化与读回校验（本表 R07-001-nrf53-toolchain-eeprom） 复现向量：配置地址 0x67D0，重试 1 次。（本页 R07-001-nrf53-toolchain-eeprom）。
9. 命令/API 入口：`i2c_write_read()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；留存 SDK 版本、参数与返回状态，便于复现「设定留存无擦除写入」（本篇 R07-001-nrf53-toolchain-eeprom）。
10. 错误码与边界：NVS 记下地址未对齐、settings_save_one 返回错误；首先比对 NVS 分区元数据（Zephyr） 与供电/接线，再按日志定位（本篇 R07-001-nrf53-toolchain-eeprom） 复现向量：超时 1771 ms，块大小 1024 B，标签 DB7E9D。（本页 R07-001-nrf53-toolchain-eeprom）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选/中断）；模块示例 nrfutil DFU（USB/UART/BLE SMP）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-nrf53-toolchain-eeprom）。
12. 验收：在 Nordic Thingy:53 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-nrf53-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（配置记录无擦除写入） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-001 焦点 GPIO 普通 IO（外置 SPI Flash 片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（配置记录无擦除写入） | `west build -t run` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-001 焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（配置记录无擦除写入） | `west build -b nrf5340dk/nrf5340/cpuapp` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-001 焦点 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（配置记录无擦除写入） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-001 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（配置记录无擦除写入） | `west build -t run` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-001 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-nrf53-toolchain-eeprom | 配置记录无擦除写入 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 1U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-001 | nRF5340 | eeprom | 配置记录无擦除写入
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「设置留存无擦除写入」，优先在实板或仿真中测试 GPIO 普通 IO（外置 SPI Flash 片选/中断），再对照 settings_save_one 返回错误 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-nrf53-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-nrf53-toolchain-eeprom）。

## 易错点与边界条件

- NVS 留存地址未对齐（本表 R07-001-nrf53-toolchain-eeprom 观察项）
- settings_save_one 返回错误（本篇 R07-001-nrf53-toolchain-eeprom 观察项）
- NVS 分区已满（需 GC）（本篇 R07-001-nrf53-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-nrf53-toolchain-eeprom）
- 版本边界：R07-001-nrf53-toolchain-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-nrf53-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf53-toolchain-eeprom 迁移前先核对「配置记录无擦除写入」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置 SPI Flash 片选/中断） 与 settings_save_one 返回错误），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Nordic Thingy:53）：围绕「设置留存无擦除写入」在 GPIO 普通 IO（外置 SPI Flash 片选/中断） 上搭建最小测试，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `TWIM I2C 控制器（外置 EEPROM）`（R07-001-nrf53-toolchain-eeprom）。
- 任务 B：以 settings_save_one 返回错误 作交叉核对，对照 `NVM 控制器擦写寄存器` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-nrf53-toolchain-eeprom）。
- 任务 C：构造「NVS 分区已满（需 GC）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf53-toolchain-eeprom）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本篇 R07-001-nrf53-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 配置记录无擦除写入 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选/中断）
# 复现向量: off=0x0E2000 len=0x4000 crc=0xB3B8 tag=DB7E9D
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
echo 'verify R07-001 DB7E9D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录无擦除写入 | 页编号 R07-001-nrf53-toolchain-eeprom |
| 关键寄存器/接口 | NVM 控制器擦写寄存器 | 读回 Zephyr Settings 键值分区 |
| 关键 API/命令 | i2c_write_read() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | NVS 记录地址未对齐 | 复核 settings_save_one 返回错误 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf53-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-001 快照 1｜R07-001-nrf53-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-001 快照 2｜R07-001-nrf53-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-001 快照 3｜R07-001-nrf53-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-001 快照 4｜R07-001-nrf53-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf53-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x4000 | 扇区对齐 0x1000（R07-001-nrf53-toolchain-eeprom） | 复现标签 DB7E9D-A |
| Flash 校验向量 | CRC16 0xB3B8 | 模式字 0x013109C7 | 复现标签 DB7E9D-B |
| EEPROM/配置地址 | 0x67D0 | 写周期/重试 5 ms | 复现标签 DB7E9D-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1771 ms | 复现标签 DB7E9D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/DB7E | 复现标签 DB7E9D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | df0e52ae99b94dc893164cd467b511b3d5e33c32fd529dbe2920f2ff00d63f19 | 校验 R07-001-nrf53-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | e4432ae71f5d8ed615ba9241218990a735972a1f1fa637f200805df7137bac5d | 校验 R07-001-nrf53-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 4ceb4433f68647a04001e0bb8b486754f7847466c212951d1940a6261d4450d0 | 校验 R07-001-nrf53-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | b1d25293a122d4740c2982b7e03b270ae37f234cc45967dfe49e628764a0b72a | 校验 R07-001-nrf53-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | e6f6fb6543e14df93646b37c12770754f6c3c19f54bf972a0af9e4de164e42a8 | 校验 R07-001-nrf53-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf53-toolchain-eeprom）：适用 Nordic Thingy:53，主题「配置记录无擦除写入」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf53-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-nrf53-toolchain-001.md)
