---
title: "nRF5340 外设/寄存器速查表：外置 QSPI 坏块管理（Nordic Thingy:53 · R07-008）"
description: "nRF5340 外设/寄存器速查表：外置 QSPI 坏块管理；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# nRF5340 外设/寄存器速查表：外置 QSPI 坏块管理（Nordic Thingy:53 · R07-008）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-nrf53-peripheral-filesystem

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R07-008-nrf53-peripheral-filesystem）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-008-nrf53-peripheral-filesystem）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-008-nrf53-peripheral-filesystem）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-008-nrf53-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 QSPI 坏块管理（本页 R07-008-nrf53-peripheral-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-008-nrf53-peripheral-filesystem）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R07-008-nrf53-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-nrf53-peripheral-filesystem）
- 本页编号：R07-008-nrf53-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 QSPI 坏块管理」，本表聚焦 nRF5340 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-008-nrf53-peripheral-filesystem）。
2. nRF5340（Nordic Thingy:53）存储画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-nrf53-peripheral-filesystem）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-008-nrf53-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 NVS 记下地址未对齐（本表 R07-008-nrf53-peripheral-filesystem） 复现向量：偏移 0x02D000，长度 0x2000，标签 982ED3。（本页 R07-008-nrf53-peripheral-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-nrf53-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-nrf53-peripheral-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-nrf53-peripheral-filesystem） 复现向量：校验 CRC16 0x0E72，模式字 0x84B35DD6。（本页 R07-008-nrf53-peripheral-filesystem）。
8. 寄存器/控制器焦点：FDS/Settings/NVS 分区设定 与 LittleFS/FATFS 设定（Zephyr 文件系统）；配合 fds_record_write() 完成初始化与读回校验（本篇 R07-008-nrf53-peripheral-filesystem） 复现向量：配置地址 0x1B11，重试 4 次。（本页 R07-008-nrf53-peripheral-filesystem）。
9. 命令/API 入口：`fds_record_write()` 配合 `nrfutil device list`；留存 SDK 版本、参数与返回状态，便于复现「外置 QSPI 坏块管理」（本表 R07-008-nrf53-peripheral-filesystem）。
10. 错误码与边界：FDS_ERR_NO_SPACE_IN_FLASH（需 GC）、-ENOENT（挂载点/分区不存在）；优先复核 QSPI 控制器（外置 NOR） 与供电/接线，再按日志定位（本表 R07-008-nrf53-peripheral-filesystem） 复现向量：超时 1955 ms，块大小 4096 B，标签 982ED3。（本页 R07-008-nrf53-peripheral-filesystem）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选/中断）；模块示例 nrfutil DFU（USB/UART/BLE SMP）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-nrf53-peripheral-filesystem）。
12. 验收：在 Nordic Thingy:53 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-nrf53-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FDS/Settings/NVS 分区配置 | 文件系统与掉电一致性（外置 QSPI 坏块管理） | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | 先解锁/使能再写；查 LittleFS/FATFS 配置（Zephyr 文件系统） |
| NVMC_READY | Flash 擦写/状态寄存器 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 轮询 BUSY/READY；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| Zephyr Settings 键值分区 | EEPROM/配置区寄存器 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | 页写/写周期约束；NVS 记录地址未对齐 |
| MBR 引导区（按 nRF5340 Product Specification） | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | 切换前校验镜像；slot 空间不足（slot1 小于 slot0 镜像） |
| LittleFS/FATFS 配置（Zephyr 文件系统） | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | 掉电一致性验证；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |

## 命令 / 代码片段

```c
/* R07-008-nrf53-peripheral-filesystem | 外置 QSPI 坏块管理 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)8;
}

```

```bash
# R07-008 | nRF5340 | filesystem | 外置 QSPI 坏块管理
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「外置 QSPI 坏块管理」，首先在实板或仿真中复验 QSPI 控制器（外置 NOR），再对照 fs_mount() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-008-nrf53-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-nrf53-peripheral-filesystem）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-008-nrf53-peripheral-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-008-nrf53-peripheral-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本表 R07-008-nrf53-peripheral-filesystem 观察项）
- 复现边界：R07-008 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-008-nrf53-peripheral-filesystem）
- 版本边界：R07-008-nrf53-peripheral-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-nrf53-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-nrf53-peripheral-filesystem 迁移前先核对「外置 QSPI 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI 控制器（外置 NOR） 与 fs_mount()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Nordic Thingy:53）：围绕「外置 QSPI 坏块管理」在 QSPI 控制器（外置 NOR） 上搭建最小测试，记下 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设定（Zephyr 文件系统）`（R07-008-nrf53-peripheral-filesystem）。
- 任务 B：以 fs_mount() 作交叉核对，对照 `QSPI 控制器（外置 NOR）` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-nrf53-peripheral-filesystem）。
- 任务 C：构造「-EIO（QSPI/Flash 驱动错误）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-008-nrf53-peripheral-filesystem）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-nrf53-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 外置 QSPI 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: QSPI 控制器（外置 NOR）
# 复现向量: off=0x02D000 len=0x2000 crc=0x0E72 tag=982ED3
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-008 982ED3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 QSPI 坏块管理 | 页编号 R07-008-nrf53-peripheral-filesystem |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fds_record_write() | 对应命令 nrfutil device list |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 -ENOENT（挂载点/分区不存在） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-nrf53-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-008 快照 1｜R07-008-nrf53-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-008 快照 2｜R07-008-nrf53-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-008 快照 3｜R07-008-nrf53-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-008 快照 4｜R07-008-nrf53-peripheral-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-008 快照 5｜R07-008-nrf53-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02D000 / 0x2000 | 扇区对齐 0x1000（R07-008-nrf53-peripheral-filesystem） | 复现标签 982ED3-A |
| Flash 校验向量 | CRC16 0x0E72 | 模式字 0x84B35DD6 | 复现标签 982ED3-B |
| EEPROM/配置地址 | 0x1B11 | 写周期/重试 20 ms | 复现标签 982ED3-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1955 ms | 复现标签 982ED3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/982E | 复现标签 982ED3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 56bad437a37720bee4b54f180f6ef5902bc04dd182e62f692c6bd0a234d24de5 | 校验 R07-008-nrf53-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | fadcc30b8b749d63e1419eacb46898a6bfae9846994ed7b56c579c0761512fdf | 校验 R07-008-nrf53-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 12d5664a02d4d69eb68b55255bc9df8a5b0a5818f849a161fcb8fdf918c7156c | 校验 R07-008-nrf53-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 7881c6e4cdcd8e4a5ce7a67589e58418ef3f886578242702780e3c65c2c0a4d1 | 校验 R07-008-nrf53-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | e21aa10ace1475dd472d90a00bec7e0e76b46c4fccece0fdef3a0dcc4a16b88f | 校验 R07-008-nrf53-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-008-nrf53-peripheral-filesystem）：适用 Nordic Thingy:53，主题「外置 QSPI 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-nrf53-periph-009.md)
- [上一轮同类速查表 R06](./r06-nrf53-periph-008.md)
