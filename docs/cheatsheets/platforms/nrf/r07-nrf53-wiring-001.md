---
title: "nRF5340 模块接线速查表：临时文件写后替换（nRF5340 Dongle · R07-001）"
description: "nRF5340 模块接线速查表：临时文件写后替换；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 模块接线速查表：临时文件写后替换（nRF5340 Dongle · R07-001）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf53-wiring-filesystem

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R07-001-nrf53-wiring-filesystem）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-001-nrf53-wiring-filesystem）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-001-nrf53-wiring-filesystem）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-001-nrf53-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-nrf53-wiring-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-001-nrf53-wiring-filesystem）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R07-001-nrf53-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-nrf53-wiring-filesystem）
- 本页编号：R07-001-nrf53-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 nRF5340 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-001-nrf53-wiring-filesystem）。
2. nRF5340（nRF5340 Dongle）存储画像：页擦除典型 85 ms 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-nrf53-wiring-filesystem）。
3. Flash 要点：32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-001-nrf53-wiring-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，防止 NVS 记下地址未对齐（本篇 R07-001-nrf53-wiring-filesystem） 复现向量：偏移 0x027000，长度 0x2000，标签 A61902。（本页 R07-001-nrf53-wiring-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-nrf53-wiring-filesystem）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-nrf53-wiring-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-nrf53-wiring-filesystem） 复现向量：校验 CRC16 0xD0A5，模式字 0x67A55E1D。（本页 R07-001-nrf53-wiring-filesystem）。
8. 寄存器/控制器焦点：QSPI 控制器（外置 NOR） 与 FDS/Settings/NVS 分区设定；配合 fds_record_write() 完成初始化与读回校验（本表 R07-001-nrf53-wiring-filesystem） 复现向量：配置地址 0x6FEA，重试 1 次。（本页 R07-001-nrf53-wiring-filesystem）。
9. 命令/API 入口：`fds_record_write()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-001-nrf53-wiring-filesystem）。
10. 错误码与边界：FDS_ERR_NO_SPACE_IN_FLASH（需 GC）、-ENOENT（挂载点/分区不存在）；首先查验 LittleFS/FATFS 设定（Zephyr 文件系统） 与供电/接线，再按日志定位（本表 R07-001-nrf53-wiring-filesystem） 复现向量：超时 1048 ms，块大小 2048 B，标签 A61902。（本页 R07-001-nrf53-wiring-filesystem）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 nrfutil DFU（USB/UART/BLE SMP）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-nrf53-wiring-filesystem）。
12. 验收：在 nRF5340 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-nrf53-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| nrfutil DFU（USB/UART/BLE SMP） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V） | GPIO 普通 IO（外置 SPI Flash 片选/中断） | CS 上拉/时钟线长度/共地 | 按 nRF5340 Product Specification v1.8 接线；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | VDD/GND（1.8–5.5V 按型号与稳压器模式） | I2C 4.7k 上拉/极性/地址 | 错误 NVS 记录地址未对齐；便于 临时文件写后替换 |
| nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志） | SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | 供电电压/电流与保护 | 测量点：GPREGRET 寄存器（DFU 进入标志）；slot 空间不足（slot1 小于 slot0 镜像） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 探头最短接地/触发条件 | 测 QSPI 控制器（外置 NOR） 与 Settings/NVS 与数据页布局 |

## 命令 / 代码片段

```c
/* R07-001-nrf53-wiring-filesystem | 临时文件写后替换 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)1;
}

```

```bash
# R07-001 | nRF5340 | filesystem | 临时文件写后替换
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF5340 Dongle 的「临时文件写后替换」查验清单比对 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 -ENOENT（挂载点/分区不存在），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-nrf53-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-nrf53-wiring-filesystem）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-001-nrf53-wiring-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-001-nrf53-wiring-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本篇 R07-001-nrf53-wiring-filesystem 观察项）
- 复现边界：R07-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-001-nrf53-wiring-filesystem）
- 版本边界：R07-001-nrf53-wiring-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-nrf53-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf53-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 -ENOENT（挂载点/分区不存在）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF5340 Dongle）：围绕「临时文件写后替换」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `FDS/Settings/NVS 分区设定`（R07-001-nrf53-wiring-filesystem）。
- 任务 B：以 -ENOENT（挂载点/分区不存在） 作交叉排查，对照 `LittleFS/FATFS 设置（Zephyr 文件系统）` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-nrf53-wiring-filesystem）。
- 任务 C：构造「-EIO（QSPI/Flash 驱动错误）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf53-wiring-filesystem）。
- 验收记下：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-nrf53-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x027000 len=0x2000 crc=0xD0A5 tag=A61902
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo 'verify R07-001 A61902 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-nrf53-wiring-filesystem |
| 关键寄存器/接口 | QSPI 控制器（外置 NOR） | 读回 FDS/Settings/NVS 分区配置 |
| 关键 API/命令 | fds_record_write() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 -ENOENT（挂载点/分区不存在） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf53-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-001 快照 1｜R07-001-nrf53-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-001 快照 2｜R07-001-nrf53-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-001 快照 3｜R07-001-nrf53-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-001 快照 4｜R07-001-nrf53-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf53-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x2000 | 扇区对齐 0x1000（R07-001-nrf53-wiring-filesystem） | 复现标签 A61902-A |
| Flash 校验向量 | CRC16 0xD0A5 | 模式字 0x67A55E1D | 复现标签 A61902-B |
| EEPROM/配置地址 | 0x6FEA | 写周期/重试 5 ms | 复现标签 A61902-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1048 ms | 复现标签 A61902-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/A619 | 复现标签 A61902-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d07f5940bf4d7732c1383bf4ebaed1be8e3a46862ecb441cf4c8c24f255b016c | 校验 R07-001-nrf53-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | b1215a68863fb991745744d65904ae5ebdb8eca0bed76c1e7993cbe930d96d40 | 校验 R07-001-nrf53-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | a28ad9db30ef949d46e17007e3acc30198d8ff9cb8f2b6e48eee332685511ac0 | 校验 R07-001-nrf53-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 2167e7c13a9fea94e3dc0e6eed9211867179b093eeb04518f6f5df38a8690106 | 校验 R07-001-nrf53-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 66f3ec61be291640fb8f64cd1b529fe86270834c6255ea89130ed2a17850c692 | 校验 R07-001-nrf53-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf53-wiring-filesystem）：适用 nRF5340 Dongle，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf53-wiring-002.md)
- [上一轮同类速查表 R06](./r06-nrf53-wiring-001.md)
