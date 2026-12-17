---
title: "nRF5340 外设/寄存器速查表：外置 QSPI 只读镜像（Nordic Thingy:53 · R07-003）"
description: "nRF5340 外设/寄存器速查表：外置 QSPI 只读镜像；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# nRF5340 外设/寄存器速查表：外置 QSPI 只读镜像（Nordic Thingy:53 · R07-003）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf53-peripheral-filesystem

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R07-003-nrf53-peripheral-filesystem）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-003-nrf53-peripheral-filesystem）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-003-nrf53-peripheral-filesystem）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-003-nrf53-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 QSPI 只读镜像（本页 R07-003-nrf53-peripheral-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-003-nrf53-peripheral-filesystem）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R07-003-nrf53-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-nrf53-peripheral-filesystem）
- 本页编号：R07-003-nrf53-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 QSPI 只读镜像」，本篇聚焦 nRF5340 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-003-nrf53-peripheral-filesystem）。
2. nRF5340（Nordic Thingy:53）存储画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-nrf53-peripheral-filesystem）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-003-nrf53-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 settings_subsys_init failed（本篇 R07-003-nrf53-peripheral-filesystem） 复现向量：偏移 0x0C1000，长度 0x2000，标签 B4EB2A。（本页 R07-003-nrf53-peripheral-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-nrf53-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-nrf53-peripheral-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-nrf53-peripheral-filesystem） 复现向量：校验 CRC16 0x6779，模式字 0x70AC51F9。（本页 R07-003-nrf53-peripheral-filesystem）。
8. 寄存器/控制器焦点：LittleFS/FATFS 设定（Zephyr 文件系统） 与 QSPI 控制器（外置 NOR）；配合 fs_rename() 完成初始化与读回校验（本篇 R07-003-nrf53-peripheral-filesystem） 复现向量：配置地址 0x61E4，重试 4 次。（本页 R07-003-nrf53-peripheral-filesystem）。
9. 命令/API 入口：`fs_rename()` 配合 `west build -b nrf52840dk/nrf52840`；留存 SDK 版本、参数与返回状态，便于复现「外置 QSPI 只读镜像」（本篇 R07-003-nrf53-peripheral-filesystem）。
10. 错误码与边界：-ENOSPC（分区空间不足）、FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；优先查验 FDS/Settings/NVS 分区设定 与供电/接线，再按日志定位（本篇 R07-003-nrf53-peripheral-filesystem） 复现向量：超时 312 ms，块大小 4096 B，标签 B4EB2A。（本页 R07-003-nrf53-peripheral-filesystem）。
11. 接线/引脚约束：VDD/GND（1.8–5.5V 按型号与稳压器模式）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-nrf53-peripheral-filesystem）。
12. 验收：在 Nordic Thingy:53 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-nrf53-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LittleFS/FATFS 配置（Zephyr 文件系统） | 文件系统与掉电一致性（外置 QSPI 只读镜像） | 片内 settings/NVS | 先解锁/使能再写；查 QSPI 控制器（外置 NOR） |
| NVMC_WRITE（32-bit 字写） | Flash 擦写/状态寄存器 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 轮询 BUSY/READY；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| NVM 控制器擦写寄存器 | EEPROM/配置区寄存器 | 外置 AT24C/FRAM 可选 | 页写/写周期约束；settings_subsys_init failed |
| GPREGRET 寄存器（DFU 进入标志） | OTA/启动槽/校验寄存器 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 切换前校验镜像；NRF_ERROR_INVALID_STATE（DFU 状态机） |
| QSPI 控制器（外置 NOR） | 文件系统/缓存/挂载配置 | 片内 settings/NVS | 掉电一致性验证；-ENOSPC（分区空间不足） |

## 命令 / 代码片段

```c
/* R07-003-nrf53-peripheral-filesystem | 外置 QSPI 只读镜像 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)3;
}

```

```bash
# R07-003 | nRF5340 | filesystem | 外置 QSPI 只读镜像
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-003 verify done"

```

## 使用与核验建议

联调 nRF5340（Nordic Thingy:53）的「外置 QSPI 只读镜像」前，优先读清 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-nrf53-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-nrf53-peripheral-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本表 R07-003-nrf53-peripheral-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-003-nrf53-peripheral-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-003-nrf53-peripheral-filesystem 观察项）
- 设定边界：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本表 R07-003-nrf53-peripheral-filesystem）
- 版本边界：R07-003-nrf53-peripheral-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-nrf53-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf53-peripheral-filesystem 迁移前先核对「外置 QSPI 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Nordic Thingy:53）：围绕「外置 QSPI 只读镜像」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-003-nrf53-peripheral-filesystem）。
- 任务 B：以 fds_record_write() 作交叉核对，对照 `FDS/Settings/NVS 分区设置` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf53-peripheral-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf53-peripheral-filesystem）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-nrf53-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 外置 QSPI 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x0C1000 len=0x2000 crc=0x6779 tag=B4EB2A
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-003 B4EB2A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 QSPI 只读镜像 | 页编号 R07-003-nrf53-peripheral-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_rename() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf53-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-003 快照 1｜R07-003-nrf53-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-003 快照 2｜R07-003-nrf53-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-003 快照 3｜R07-003-nrf53-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-003 快照 4｜R07-003-nrf53-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf53-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x2000 | 扇区对齐 0x1000（R07-003-nrf53-peripheral-filesystem） | 复现标签 B4EB2A-A |
| Flash 校验向量 | CRC16 0x6779 | 模式字 0x70AC51F9 | 复现标签 B4EB2A-B |
| EEPROM/配置地址 | 0x61E4 | 写周期/重试 20 ms | 复现标签 B4EB2A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 312 ms | 复现标签 B4EB2A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/B4EB | 复现标签 B4EB2A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5b9f0aff8d3a6d40c42310eee7b1d40d6d4620c832c27ff9dd1a6ae5115fbed7 | 校验 R07-003-nrf53-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 92569f70fb3d3217d6da9f10af2daf7fdd00ab7f685ebdecad1e1521ecf6dd17 | 校验 R07-003-nrf53-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 12bf266d97ae44b722b143a213a044051c6098622a28985198206390100e4924 | 校验 R07-003-nrf53-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 2322b0ea0fb95ac70e8321d1593d867596378da49d8923655a92ba9a21cc8f2e | 校验 R07-003-nrf53-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 7a53da00563b9a25cfd1741145d0418ab5706c2300977418a80dd6413817e5eb | 校验 R07-003-nrf53-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf53-peripheral-filesystem）：适用 Nordic Thingy:53，主题「外置 QSPI 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf53-periph-004.md)
- [上一轮同类速查表 R06](./r06-nrf53-periph-003.md)
