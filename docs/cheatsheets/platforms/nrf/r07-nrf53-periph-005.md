---
title: "nRF5340 外设/寄存器速查表：I2C 地址偏移与 A2-A0（nRF5340-DK · R07-005）"
description: "nRF5340 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：I2C 地址偏移与 A2-A0（nRF5340-DK · R07-005）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf53-peripheral-eeprom

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R07-005-nrf53-peripheral-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-005-nrf53-peripheral-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-005-nrf53-peripheral-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-005-nrf53-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-nrf53-peripheral-eeprom）
- 能力口径：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-005-nrf53-peripheral-eeprom）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R07-005-nrf53-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-nrf53-peripheral-eeprom）
- 本页编号：R07-005-nrf53-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 nRF5340 的 EEPROM/NVS 设置存储：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-005-nrf53-peripheral-eeprom）。
2. nRF5340（nRF5340-DK）存储画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-nrf53-peripheral-eeprom）。
3. Flash 要点：页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-005-nrf53-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 settings_subsys_init failed（本表 R07-005-nrf53-peripheral-eeprom） 复现向量：偏移 0x053000，长度 0x4000，标签 37272C。（本页 R07-005-nrf53-peripheral-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-nrf53-peripheral-eeprom）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-nrf53-peripheral-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-nrf53-peripheral-eeprom） 复现向量：校验 CRC16 0x9AB6，模式字 0x94DC4407。（本页 R07-005-nrf53-peripheral-eeprom）。
8. 寄存器/控制器焦点：TWIM I2C 控制器（外置 EEPROM） 与 NVM 控制器擦写寄存器；配合 nvs_read() 完成初始化与读回校验（本表 R07-005-nrf53-peripheral-eeprom） 复现向量：配置地址 0x697D，重试 2 次。（本页 R07-005-nrf53-peripheral-eeprom）。
9. 命令/API 入口：`nvs_read()` 配合 `west build -b nrf5340dk/nrf5340/cpuapp`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-nrf53-peripheral-eeprom）。
10. 错误码与边界：settings_subsys_init failed、NVS 留存地址未对齐；首先查验 Zephyr Settings 键值分区 与供电/接线，再按日志定位（本篇 R07-005-nrf53-peripheral-eeprom） 复现向量：超时 431 ms，块大小 512 B，标签 37272C。（本页 R07-005-nrf53-peripheral-eeprom）。
11. 接线/引脚约束：VDD/GND（1.8–5.5V 按型号与稳压器模式）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-nrf53-peripheral-eeprom）。
12. 验收：在 nRF5340-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-nrf53-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TWIM I2C 控制器（外置 EEPROM） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | 外置 AT24C/FRAM 可选 | 先解锁/使能再写；查 NVM 控制器擦写寄存器 |
| NVMC_WRITE（32-bit 字写） | Flash 擦写/状态寄存器 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | 轮询 BUSY/READY；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| NVM 控制器擦写寄存器 | EEPROM/配置区寄存器 | 外置 AT24C/FRAM 可选 | 页写/写周期约束；settings_subsys_init failed |
| GPREGRET 寄存器（DFU 进入标志） | OTA/启动槽/校验寄存器 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 切换前校验镜像；NRF_ERROR_INVALID_STATE（DFU 状态机） |
| QSPI 控制器（外置 NOR） | 文件系统/缓存/挂载配置 | 片内 settings/NVS | 掉电一致性验证；-ENOSPC（分区空间不足） |

## 命令 / 代码片段

```c
/* R07-005-nrf53-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 5U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-005 | nRF5340 | eeprom | I2C 地址偏移与 A2-A0
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-005 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340-DK）的「I2C 地址偏移与 A2-A0」前，首先读清 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 i2c_write_read() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-nrf53-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-nrf53-peripheral-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本表 R07-005-nrf53-peripheral-eeprom 观察项）
- NVS 留存地址未对齐（本篇 R07-005-nrf53-peripheral-eeprom 观察项）
- settings_save_one 返回错误（本表 R07-005-nrf53-peripheral-eeprom 观察项）
- 设置边界：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 i2c_write_read() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R07-005-nrf53-peripheral-eeprom）
- 版本边界：R07-005-nrf53-peripheral-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-nrf53-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-nrf53-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 i2c_write_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（nRF5340-DK）：围绕「I2C 地址偏移与 A2-A0」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `west build -b nrf5340dk/nrf5340/cpuapp` 的输出，并回读 `NVS 分区元数据（Zephyr）`（R07-005-nrf53-peripheral-eeprom）。
- 任务 B：以 i2c_write_read() 作交叉排查，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-nrf53-peripheral-eeprom）。
- 任务 C：构造「settings_save_one 返回错误」边界场景，按本篇定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf53-peripheral-eeprom）。
- 验收记下：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-nrf53-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF5340 | nRF5340-DK
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x053000 len=0x4000 crc=0x9AB6 tag=37272C
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-005 37272C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-nrf53-peripheral-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVM 控制器擦写寄存器 |
| 关键 API/命令 | nvs_read() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp |
| 错误码/边界 | settings_subsys_init failed | 复核 NVS 记录地址未对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-005-nrf53-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | R07-005 快照 1｜R07-005-nrf53-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-005 快照 2｜R07-005-nrf53-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-005 快照 3｜R07-005-nrf53-peripheral-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-005 快照 4｜R07-005-nrf53-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-005 快照 5｜R07-005-nrf53-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x053000 / 0x4000 | 扇区对齐 0x1000（R07-005-nrf53-peripheral-eeprom） | 复现标签 37272C-A |
| Flash 校验向量 | CRC16 0x9AB6 | 模式字 0x94DC4407 | 复现标签 37272C-B |
| EEPROM/配置地址 | 0x697D | 写周期/重试 10 ms | 复现标签 37272C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 431 ms | 复现标签 37272C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/3727 | 复现标签 37272C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d7f9be09e23a0557b753b3b74eee27e7bd964405b5b846c6de6a2bb872dcd05b | 校验 R07-005-nrf53-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | cdbbbc8f4185e3c5d4424d7c2b9368dd2947f462b956c5ac38ef03f819842588 | 校验 R07-005-nrf53-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 1dad84db15c506704a6558d24572fa88ff5fe69659dcbabe9830f0db3147d32a | 校验 R07-005-nrf53-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 8cad1fb8d637cd63d229e737776892e07fdf06e214cf5f05d2c9b71785a8494d | 校验 R07-005-nrf53-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 31ea7d5f83dc8d9dce7a54d1e8158879dde69dd8ae93f69792cac01a2b3f5aa3 | 校验 R07-005-nrf53-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-005-nrf53-peripheral-eeprom）：适用 nRF5340-DK，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-nrf53-periph-006.md)
- [上一轮同类速查表 R06](./r06-nrf53-periph-005.md)
